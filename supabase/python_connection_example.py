"""
AI HealthMate – Example FastAPI / Supabase Connection & CRUD Reference
======================================================================
Reference implementation showing how to connect the FastAPI backend to
Supabase (PostgreSQL) using the official `supabase` Python SDK (`supabase-py`).

Prerequisites:
    pip install supabase python-dotenv

Environment variables (backend/.env — NEVER hardcode or commit secrets):
    SUPABASE_URL=https://YOUR_PROJECT_REF.supabase.co
    SUPABASE_SERVICE_ROLE_KEY=your_server_side_secret_key

Security Notice:
    - Because `supabase/schema.sql` enables strict RLS with default DENY for
      `anon` and `authenticated` roles (no Supabase Auth implemented yet),
      the FastAPI server must use the server-only `SUPABASE_SERVICE_ROLE_KEY`.
    - NEVER expose `SUPABASE_SERVICE_ROLE_KEY` to frontend code, browser
      bundles, API responses, or logs.
"""

import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv

try:
    from supabase import Client, create_client
except ImportError:  # pragma: no cover - example file only
    Client = Any
    create_client = None

# Load backend/.env relative to project root
load_dotenv(os.path.join(os.path.dirname(__file__), "..", "backend", ".env"))

_supabase_client: Optional[Client] = None


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def get_supabase_client() -> Client:
    """Return a singleton server-side Supabase client configured from env vars."""
    global _supabase_client
    if _supabase_client is not None:
        return _supabase_client

    if create_client is None:
        raise RuntimeError("Install the official SDK first: pip install supabase")

    url = (os.getenv("SUPABASE_URL") or "").strip()
    service_key = (os.getenv("SUPABASE_SERVICE_ROLE_KEY") or "").strip()
    if not url or not service_key:
        raise RuntimeError(
            "SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set in backend/.env."
        )

    _supabase_client = create_client(url, service_key)
    return _supabase_client


# ============================================================================
# 1. chat_sessions CRUD
# ============================================================================

def create_or_get_session(
    session_id: Optional[str],
    title: str = "New Health Consultation",
    language: str = "en",
) -> Dict[str, Any]:
    sb = get_supabase_client()
    if session_id:
        res = sb.table("chat_sessions").select("*").eq("id", session_id).limit(1).execute()
        if res.data:
            row = res.data[0]
            return {
                "id": row["id"],
                "title": row["title"],
                "language": row["language"],
                "state": row["state_json"] or {},
                "created_at": row["created_at"],
                "updated_at": row["updated_at"],
            }

    new_id = session_id or str(uuid.uuid4())
    ts = now_iso()
    initial_state = {
        "symptoms": [],
        "duration": None,
        "severity_hint": None,
        "turn_count": 0,
        "asked_fields": [],
        "answered_details": {},
        "history_record_id": None,
    }
    row = {
        "id": new_id,
        "title": title,
        "language": language,
        "state_json": initial_state,
        "created_at": ts,
        "updated_at": ts,
    }
    sb.table("chat_sessions").insert(row).execute()
    return {
        "id": new_id,
        "title": title,
        "language": language,
        "state": initial_state,
        "created_at": ts,
        "updated_at": ts,
    }


def list_sessions() -> List[Dict[str, Any]]:
    sb = get_supabase_client()
    res = (
        sb.table("chat_sessions")
        .select("id, title, language, created_at, updated_at, chat_messages(count)")
        .order("updated_at", desc=True)
        .execute()
    )
    sessions = []
    for r in res.data or []:
        msg_counts = r.get("chat_messages") or []
        msg_count = msg_counts[0]["count"] if msg_counts else 0
        sessions.append(
            {
                "id": r["id"],
                "title": r["title"],
                "language": r["language"],
                "message_count": msg_count,
                "created_at": r["created_at"],
                "updated_at": r["updated_at"],
            }
        )
    return sessions


def update_session_state(
    session_id: str,
    state: Dict[str, Any],
    title: Optional[str] = None,
    language: Optional[str] = None,
) -> None:
    sb = get_supabase_client()
    update_fields: Dict[str, Any] = {"state_json": state, "updated_at": now_iso()}
    if title:
        update_fields["title"] = title
    if language:
        update_fields["language"] = language
    sb.table("chat_sessions").update(update_fields).eq("id", session_id).execute()


def update_session_language(session_id: str, language: str) -> bool:
    sb = get_supabase_client()
    res = (
        sb.table("chat_sessions")
        .update({"language": language, "updated_at": now_iso()})
        .eq("id", session_id)
        .execute()
    )
    return bool(res.data)


def delete_session(session_id: str) -> bool:
    """Deletes the session; chat_messages cascade automatically via FK."""
    sb = get_supabase_client()
    res = sb.table("chat_sessions").delete().eq("id", session_id).execute()
    return bool(res.data)


# ============================================================================
# 2. chat_messages CRUD
# ============================================================================

def save_message(
    session_id: str,
    role: str,
    content: str,
    payload: Optional[Dict[str, Any]] = None,
) -> str:
    sb = get_supabase_client()
    msg_id = str(uuid.uuid4())
    ts = now_iso()
    sb.table("chat_messages").insert(
        {
            "id": msg_id,
            "session_id": session_id,
            "role": role,
            "content": content,
            "payload_json": payload,
            "created_at": ts,
        }
    ).execute()
    sb.table("chat_sessions").update({"updated_at": ts}).eq("id", session_id).execute()
    return msg_id


def get_session_messages(session_id: str) -> List[Dict[str, Any]]:
    sb = get_supabase_client()
    res = (
        sb.table("chat_messages")
        .select("*")
        .eq("session_id", session_id)
        .order("created_at", desc=False)
        .execute()
    )
    return [
        {
            "id": r["id"],
            "session_id": r["session_id"],
            "role": r["role"],
            "content": r["content"],
            "payload": r["payload_json"],
            "timestamp": r["created_at"],
        }
        for r in (res.data or [])
    ]


# ============================================================================
# 3. health_profile CRUD (singleton id = 1)
# ============================================================================

def get_health_profile() -> Dict[str, Any]:
    sb = get_supabase_client()
    res = sb.table("health_profile").select("*").eq("id", 1).limit(1).execute()
    if not res.data:
        return {
            "consent_given": False,
            "name": "",
            "age": "",
            "gender": "",
            "existing_conditions": [],
            "allergies": [],
            "current_medications": [],
            "medical_history": "",
            "updated_at": None,
        }
    row = res.data[0]
    data = dict(row["data_json"] or {})
    data["consent_given"] = bool(row["consent_given"])
    data["updated_at"] = row["updated_at"]
    return data


def save_health_profile(profile: Dict[str, Any]) -> Dict[str, Any]:
    sb = get_supabase_client()
    ts = now_iso()
    consent = bool(profile.get("consent_given"))
    data_payload = {
        "name": profile.get("name", ""),
        "age": profile.get("age", ""),
        "gender": profile.get("gender", ""),
        "existing_conditions": profile.get("existing_conditions", []),
        "allergies": profile.get("allergies", []),
        "current_medications": profile.get("current_medications", []),
        "medical_history": profile.get("medical_history", ""),
    }
    sb.table("health_profile").upsert(
        {
            "id": 1,
            "consent_given": consent,
            "data_json": data_payload,
            "updated_at": ts,
        },
        on_conflict="id",
    ).execute()
    return {**data_payload, "consent_given": consent, "updated_at": ts}


def clear_health_profile() -> None:
    sb = get_supabase_client()
    sb.table("health_profile").delete().eq("id", 1).execute()


# ============================================================================
# 4. symptom_history CRUD
# ============================================================================

def save_symptom_history(
    session_id: Optional[str],
    symptoms: List[str],
    duration: Optional[str],
    severity: str,
    severity_color: str,
    conditions: List[Dict[str, Any]],
    recommendation: Optional[Dict[str, Any]],
    summary: str,
    record_id: Optional[str] = None,
) -> str:
    sb = get_supabase_client()
    rec_id = record_id or str(uuid.uuid4())
    sb.table("symptom_history").upsert(
        {
            "id": rec_id,
            "session_id": session_id,
            "timestamp": now_iso(),
            "symptoms_json": symptoms,
            "duration": duration,
            "severity": severity,
            "severity_color": severity_color,
            "conditions_json": conditions,
            "recommendation_json": recommendation,
            "summary": summary,
        },
        on_conflict="id",
    ).execute()
    return rec_id


def list_symptom_history() -> List[Dict[str, Any]]:
    sb = get_supabase_client()
    res = sb.table("symptom_history").select("*").order("timestamp", desc=True).execute()
    return [
        {
            "id": r["id"],
            "session_id": r["session_id"],
            "timestamp": r["timestamp"],
            "symptoms": r["symptoms_json"],
            "duration": r["duration"],
            "severity": r["severity"],
            "severity_color": r["severity_color"],
            "possible_conditions": r["conditions_json"],
            "doctor_recommendation": r["recommendation_json"],
            "summary": r["summary"],
        }
        for r in (res.data or [])
    ]


def delete_symptom_history(record_id: str) -> bool:
    sb = get_supabase_client()
    res = sb.table("symptom_history").delete().eq("id", record_id).execute()
    return bool(res.data)


# ============================================================================
# 5. medical_reports CRUD
# ============================================================================

def save_report_analysis(filename: str, file_type: str, analysis: Dict[str, Any]) -> str:
    sb = get_supabase_client()
    rep_id = str(uuid.uuid4())
    ts = now_iso()
    stored_analysis = {**analysis, "id": rep_id, "created_at": ts}
    sb.table("medical_reports").insert(
        {
            "id": rep_id,
            "filename": filename,
            "file_type": file_type,
            "analysis_json": stored_analysis,
            "created_at": ts,
        }
    ).execute()
    return rep_id


def list_reports() -> List[Dict[str, Any]]:
    sb = get_supabase_client()
    res = sb.table("medical_reports").select("analysis_json").order("created_at", desc=True).execute()
    return [r["analysis_json"] for r in (res.data or [])]


def delete_report(report_id: str) -> bool:
    sb = get_supabase_client()
    res = sb.table("medical_reports").delete().eq("id", report_id).execute()
    return bool(res.data)
