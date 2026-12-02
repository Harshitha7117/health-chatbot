# SQLite to Supabase (PostgreSQL) Migration Guide

This guide explains how to safely migrate existing local records from `backend/healthmate.db` (SQLite) into your Supabase PostgreSQL database while preserving existing UUIDs, timestamps, JSON payloads, and foreign-key relationships.

> **Privacy & Authorization Warning:** Before migrating any data to a cloud-hosted database, verify that you have explicit authorization to store those records in Supabase. Never upload real patient records or sensitive personal health information without consent and appropriate access controls.

---

## Step 1: Back Up Your Existing SQLite Database

Always create a timestamped backup before running any migration or export:

```powershell
# From the project root
Copy-Item backend\healthmate.db "backend\healthmate.db.backup-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
```

Verify SQLite integrity and record current row counts:

```powershell
.\backend\venv\Scripts\python.exe -c "import sqlite3; c=sqlite3.connect(r'backend\healthmate.db'); print('integrity:', c.execute('PRAGMA integrity_check').fetchone()[0]); print({t: c.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0] for t in ['chat_sessions','chat_messages','health_profile','symptom_history','medical_reports']})"
```

---

## Step 2: Provision the Supabase Schema

1. Open **Supabase Dashboard → SQL Editor → New query**.
2. Paste the entire contents of `supabase/schema.sql` and click **Run**.
3. Do **not** run `supabase/seed.sql` if you are migrating real/existing data.

---

## Step 3: Migration Order & Data Transformations

Because `chat_messages` and `symptom_history` reference `chat_sessions(id)`, rows **must** be inserted in parent-before-child order:

| Order | Table | Key Transformations (SQLite → PostgreSQL) |
| :-: | :--- | :--- |
| 1 | `chat_sessions` | `id` (UUID string → `UUID`), `state_json` (JSON string → `JSONB`), normalize `language` to `en`/`kn`/`hi`/`hinglish`, ISO timestamps → `TIMESTAMPTZ`. |
| 2 | `chat_messages` | `id`, `session_id` (UUID string → `UUID`), `payload_json` (`NULL` or parsed JSON → `JSONB`). Skip any orphan message whose `session_id` does not exist in `chat_sessions`. |
| 3 | `health_profile` | Only migrate if `consent_given = 1` (and you are authorized to store it). Convert `consent_given` (`0`/`1` → `FALSE`/`TRUE`), `data_json` (JSON string → `JSONB`). |
| 4 | `symptom_history` | `id` (UUID string → `UUID`). If `session_id` references a deleted session not present in `chat_sessions`, map `session_id` to `NULL` so the foreign key (`ON DELETE SET NULL`) remains valid while preserving the history record. Parse `symptoms_json`, `conditions_json`, `recommendation_json` → `JSONB`. |
| 5 | `medical_reports` | `id` (UUID string → `UUID`), `analysis_json` (JSON string → `JSONB`). |

---

## Step 4: Run a Safe Migration Script (Example)

Install `supabase` in `backend\venv`:

```powershell
.\backend\venv\Scripts\pip.exe install supabase
```

Set `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` in `backend/.env` (never hardcode keys), then save and run the example migration script below (for example as `migrate_sqlite_to_supabase.py`, outside `git` or deleted after verification):

```python
"""
One-time idempotent migration from backend/healthmate.db (SQLite) to Supabase.
- Preserves existing UUIDs, timestamps, JSON payloads, and relationships.
- Uses upsert so re-running does not duplicate records.
- Requires explicit --confirm-authorized flag before uploading any records.
"""

import argparse
import json
import os
import sqlite3
from dotenv import load_dotenv
from supabase import create_client

VALID_LANGUAGES = {"en", "kn", "hi", "hinglish"}
VALID_SEVERITIES = {"Low", "Moderate", "High", "Emergency"}
VALID_COLORS = {"green", "yellow", "orange", "red"}


def parse_json_col(raw, default):
    if raw is None or raw == "":
        return default
    if isinstance(raw, (dict, list)):
        return raw
    return json.loads(raw)


def main():
    parser = argparse.ArgumentParser(description="Migrate AI HealthMate SQLite data to Supabase")
    parser.add_argument("--sqlite-path", default=os.path.join("backend", "healthmate.db"))
    parser.add_argument("--dry-run", action="store_true", help="Inspect and validate rows without writing to Supabase")
    parser.add_argument(
        "--confirm-authorized",
        action="store_true",
        help="Required confirmation that you are authorized to upload these records to Supabase",
    )
    args = parser.parse_args()

    if not args.dry_run and not args.confirm_authorized:
        raise SystemExit(
            "Aborted: pass --confirm-authorized after confirming you have permission to upload these records, "
            "or run with --dry-run first."
        )

    load_dotenv(os.path.join("backend", ".env"))
    url = (os.getenv("SUPABASE_URL") or "").strip()
    service_key = (os.getenv("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
    if not args.dry_run and (not url or not service_key):
        raise SystemExit("Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY in backend/.env")

    conn = sqlite3.connect(args.sqlite_path)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()

        # 1. chat_sessions
        sessions = []
        valid_session_ids = set()
        for r in cur.execute("SELECT * FROM chat_sessions"):
            lang = r["language"] if r["language"] in VALID_LANGUAGES else "en"
            valid_session_ids.add(r["id"])
            sessions.append({
                "id": r["id"],
                "title": r["title"],
                "language": lang,
                "state_json": parse_json_col(r["state_json"], {}),
                "created_at": r["created_at"],
                "updated_at": r["updated_at"],
            })

        # 2. chat_messages
        messages = []
        for r in cur.execute("SELECT * FROM chat_messages ORDER BY created_at ASC"):
            if r["session_id"] not in valid_session_ids:
                continue
            messages.append({
                "id": r["id"],
                "session_id": r["session_id"],
                "role": r["role"],
                "content": r["content"],
                "payload_json": parse_json_col(r["payload_json"], None),
                "created_at": r["created_at"],
            })

        # 3. health_profile (only consented row)
        profiles = []
        for r in cur.execute("SELECT * FROM health_profile WHERE id = 1"):
            if bool(r["consent_given"]):
                profiles.append({
                    "id": 1,
                    "consent_given": True,
                    "data_json": parse_json_col(r["data_json"], {}),
                    "updated_at": r["updated_at"],
                })

        # 4. symptom_history (nullify session_id if the original chat was deleted)
        history = []
        for r in cur.execute("SELECT * FROM symptom_history"):
            sid = r["session_id"] if r["session_id"] in valid_session_ids else None
            sev = r["severity"] if r["severity"] in VALID_SEVERITIES else "Low"
            col = r["severity_color"] if r["severity_color"] in VALID_COLORS else "green"
            history.append({
                "id": r["id"],
                "session_id": sid,
                "timestamp": r["timestamp"],
                "symptoms_json": parse_json_col(r["symptoms_json"], []),
                "duration": r["duration"],
                "severity": sev,
                "severity_color": col,
                "conditions_json": parse_json_col(r["conditions_json"], []),
                "recommendation_json": parse_json_col(r["recommendation_json"], None),
                "summary": r["summary"],
            })

        # 5. medical_reports
        reports = []
        for r in cur.execute("SELECT * FROM medical_reports"):
            reports.append({
                "id": r["id"],
                "filename": r["filename"],
                "file_type": r["file_type"],
                "analysis_json": parse_json_col(r["analysis_json"], {}),
                "created_at": r["created_at"],
            })
    finally:
        conn.close()

    print(
        f"Prepared rows -> chat_sessions={len(sessions)}, chat_messages={len(messages)}, "
        f"health_profile={len(profiles)}, symptom_history={len(history)}, medical_reports={len(reports)}"
    )

    if args.dry_run:
        print("Dry run complete. No data was uploaded.")
        return

    sb = create_client(url, service_key)
    if sessions:
        sb.table("chat_sessions").upsert(sessions, on_conflict="id").execute()
    if messages:
        sb.table("chat_messages").upsert(messages, on_conflict="id").execute()
    if profiles:
        sb.table("health_profile").upsert(profiles, on_conflict="id").execute()
    if history:
        sb.table("symptom_history").upsert(history, on_conflict="id").execute()
    if reports:
        sb.table("medical_reports").upsert(reports, on_conflict="id").execute()

    print("Migration completed successfully.")


if __name__ == "__main__":
    main()
```

---

## Step 5: Verify Row Counts in Supabase

After migrating, run this query in **Supabase Dashboard → SQL Editor** and compare counts against Step 1:

```sql
SELECT 'chat_sessions'   AS table_name, COUNT(*) AS row_count FROM public.chat_sessions
UNION ALL
SELECT 'chat_messages'   AS table_name, COUNT(*) AS row_count FROM public.chat_messages
UNION ALL
SELECT 'health_profile'  AS table_name, COUNT(*) AS row_count FROM public.health_profile
UNION ALL
SELECT 'symptom_history' AS table_name, COUNT(*) AS row_count FROM public.symptom_history
UNION ALL
SELECT 'medical_reports' AS table_name, COUNT(*) AS row_count FROM public.medical_reports;
```

Keep your local `backend/healthmate.db` backup intact until you have verified every chat thread, language setting, profile, symptom history entry, and medical report in Supabase.
