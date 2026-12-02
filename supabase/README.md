# AI HealthMate – Supabase (PostgreSQL) Setup & Integration Guide

This folder contains everything required to provision a PostgreSQL database for **AI HealthMate** on [Supabase](https://supabase.com/), understand the Row Level Security (RLS) model, connect the FastAPI backend, and optionally migrate records from the local SQLite database (`backend/healthmate.db`).

> **Note:** Your existing FastAPI backend currently remains connected to SQLite (`backend/healthmate.db`). Nothing in `backend/` or `frontend/` has been modified yet.

---

## Files in This Folder

| File | Purpose |
| :--- | :--- |
| `schema.sql` | **Copy-paste this file into the Supabase SQL Editor** to create all 5 tables, constraints, triggers, indexes, and strict RLS rules. |
| `seed.sql` | Optional fictional/synthetic demo records (do **not** run on production databases with real user data). |
| `python_connection_example.py` | Reference Python module showing how to connect FastAPI to Supabase and perform CRUD on all 5 tables using `supabase-py`. |
| `migration_guide.md` | Step-by-step instructions and sample script to migrate existing SQLite records into Supabase while preserving IDs and relationships. |
| `README.md` | This setup, security, and backend integration guide. |

---

## Step 1: Create a Supabase Project

1. Sign in to [Supabase Dashboard](https://supabase.com/dashboard) and click **New project**.
2. Choose an organization, project name (for example, `ai-healthmate`), a strong database password, and a region close to your users.
3. Wait for the PostgreSQL database to finish provisioning.

---

## Step 2: Execute `schema.sql` in Supabase SQL Editor

1. In the Supabase Dashboard sidebar, open **SQL Editor**.
2. Click **New query**.
3. Open `supabase/schema.sql` from this repository, copy its full contents, and paste it into the editor.
4. Click **Run**.
5. Confirm all 5 tables exist under **Table Editor** (`public` schema):
   - `chat_sessions`
   - `chat_messages`
   - `health_profile`
   - `symptom_history`
   - `medical_reports`
6. *(Optional — Demo Only)* If you want fictional demo records for testing, open a new query and run `supabase/seed.sql`.

---

## Step 3: Understand Row Level Security (RLS) & Authentication

AI HealthMate **does not currently implement user authentication** (no Supabase Auth login, no JWT verification, and `health_profile` uses a single local row `id = 1`).

Because health profiles, symptom logs, and medical report analyses are sensitive medical data, `supabase/schema.sql` applies a **deny-by-default** security posture:

1. **RLS is enabled on all 5 tables** (`ALTER TABLE ... ENABLE ROW LEVEL SECURITY`).
2. **No permissive `anon` or `authenticated` policies are created**—and direct table grants to `anon` and `authenticated` are explicitly revoked (`REVOKE ALL`).
3. **Public browser clients cannot read, insert, update, or delete any table** using the `anon` / publishable key.
4. **Server-side FastAPI access only:** Until authentication is added, only the trusted FastAPI backend should access Supabase using the server-only secret/service-role key (or direct server PostgreSQL connection).

### Required Changes Before Production Multi-User Access

Before deploying AI HealthMate for multiple real users or allowing direct browser access to Supabase:

1. **Implement Authentication:** Add Supabase Auth (email/password, OAuth, or magic link) in the frontend and verify the user's Supabase JWT on FastAPI endpoints (or pass the authenticated JWT to Supabase).
2. **Add Per-User Ownership Columns:**
   - Add `user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE` to `chat_sessions`, `health_profile`, `symptom_history`, and `medical_reports`.
   - Update `health_profile` to remove `CHECK (id = 1)` and enforce `UNIQUE (user_id)` so each authenticated user owns their own profile.
3. **Create Strict Ownership RLS Policies:** Grant scoped permissions to `authenticated` and enforce `USING (auth.uid() = user_id) WITH CHECK (auth.uid() = user_id)` (and join through `chat_sessions` for `chat_messages`). See the commented blueprint at the bottom of `supabase/schema.sql`.
4. **Never use `USING (true)` on medical tables.**

---

## Step 4: FastAPI Backend Integration Guide

### 1. Required Python Package

When you are ready to switch `backend/database.py` from SQLite to Supabase, install the official Python client inside `backend\venv`:

```powershell
.\backend\venv\Scripts\pip.exe install supabase
```

*(Alternatively, for direct SQL queries with connection pooling, you may install `psycopg[binary]` and connect via Supabase's Supavisor pooler URI.)*

### 2. Required Environment Variables (`backend/.env`)

Retrieve your project credentials from **Supabase Dashboard → Project Settings → API** (and **Database** if using a direct PostgreSQL URI). Add these placeholders to `backend/.env`—**never commit `backend/.env` to Git**:

```env
# Supabase Project URL (safe identifier, used by backend)
SUPABASE_URL=https://YOUR_PROJECT_REF.supabase.co

# Supabase Publishable / Anon Key (public client key — blocked by RLS on medical tables until Auth is added)
SUPABASE_ANON_KEY=your_supabase_anon_or_publishable_key

# Server-Side Secret / Service-Role Key (STRICTLY BACKEND ONLY — bypasses RLS; NEVER put in frontend/.env!)
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_or_secret_key

# Optional: Direct Postgres Connection URI (Supavisor Transaction/Session Pooler) if using psycopg/SQLAlchemy
# SUPABASE_DB_URL=postgresql://postgres.YOUR_PROJECT_REF:YOUR_DB_PASSWORD@aws-0-REGION.pooler.supabase.com:6543/postgres?sslmode=require
```

### 3. Key Handling Rules

| Key | Where It Belongs | Security Rule |
| :--- | :--- | :--- |
| `SUPABASE_URL` | `backend/.env` | Safe project URL; never hardcode in source files. |
| `SUPABASE_ANON_KEY` (Publishable Key) | Frontend only after Auth + RLS policies exist | Cannot access AI HealthMate tables today because RLS denies `anon`. |
| `SUPABASE_SERVICE_ROLE_KEY` (Secret Key) | **Backend (`backend/.env`) ONLY** | Bypasses RLS. Never place in `frontend/.env`, Vite `VITE_*` variables, client bundles, or logs. |

### 4. Connection Approach & CRUD Reference

See `supabase/python_connection_example.py` for a complete working example using `supabase-py` covering:

- Singleton `get_supabase_client()` initialization from environment variables
- `chat_sessions` (`create_or_get_session`, `list_sessions`, `update_session_state`, `update_session_language`, `delete_session`)
- `chat_messages` (`save_message`, `get_session_messages`)
- `health_profile` (`get_health_profile`, `save_health_profile`, `clear_health_profile`)
- `symptom_history` (`save_symptom_history`, `list_symptom_history`, `delete_symptom_history`)
- `medical_reports` (`save_report_analysis`, `list_reports`, `delete_report`)

---

## Schema Comparison: SQLite vs. Supabase PostgreSQL

| SQLite (`backend/database.py`) | Supabase PostgreSQL (`supabase/schema.sql`) | Notes |
| :--- | :--- | :--- |
| `id TEXT PRIMARY KEY` | `id UUID PRIMARY KEY DEFAULT gen_random_uuid()` | Matches `uuid.uuid4()` already generated by `backend/database.py`. |
| `health_profile.id INTEGER CHECK (id = 1)` | `id SMALLINT PRIMARY KEY DEFAULT 1 CHECK (id = 1)` | Preserves singleton profile design until multi-user Auth is added. |
| `consent_given INTEGER DEFAULT 0` | `consent_given BOOLEAN NOT NULL DEFAULT FALSE` | Native boolean matching `HealthProfileIn.consent_given`. |
| `*_json TEXT` | `*_json JSONB` | Same column names with native JSONB storage and validation. |
| `created_at` / `updated_at` / `timestamp TEXT` | `TIMESTAMPTZ NOT NULL DEFAULT NOW()` | Direct ISO-8601 UTC compatibility with `now_iso()`. |
| `symptom_history.session_id TEXT` (unconstrained) | `session_id UUID REFERENCES chat_sessions(id) ON DELETE SET NULL` | Enforces referential integrity while preserving history if a chat session is deleted. |
