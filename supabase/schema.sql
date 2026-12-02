-- ============================================================================
-- AI HealthMate – Supabase (PostgreSQL) Schema
-- ============================================================================
-- Directly executable in:
--   Supabase Dashboard -> SQL Editor -> New Query -> Run
--
-- Faithfully mirrors the existing 5-table SQLite schema in backend/database.py:
--   1. public.chat_sessions
--   2. public.chat_messages
--   3. public.health_profile
--   4. public.symptom_history
--   5. public.medical_reports
--
-- Security Model:
--   - Row Level Security (RLS) is ENABLED on all 5 tables.
--   - AI HealthMate does NOT yet implement Supabase Auth / multi-user login.
--   - Therefore, NO public/anon permissive policies are created (default DENY).
--   - Public `anon` and `authenticated` table privileges are explicitly revoked
--     so sensitive health data cannot be accessed from a browser client.
--   - Access must occur strictly server-side through FastAPI using the
--     server-only Supabase secret/service-role key (or direct Postgres role),
--     until Supabase Auth + per-user `user_id` ownership columns are added.
-- ============================================================================

BEGIN;

-- Ensure gen_random_uuid() is available (enabled by default on Supabase)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ----------------------------------------------------------------------------
-- Shared trigger function: automatically keep updated_at current in UTC
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.set_updated_at()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$;

-- ============================================================================
-- 1. chat_sessions
-- Matches SQLite:
--   id TEXT PRIMARY KEY
--   title TEXT NOT NULL
--   language TEXT NOT NULL DEFAULT 'en'
--   state_json TEXT NOT NULL DEFAULT '{}'
--   created_at TEXT NOT NULL
--   updated_at TEXT NOT NULL
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL DEFAULT 'New Health Consultation',
    language TEXT NOT NULL DEFAULT 'en'
        CONSTRAINT chk_chat_sessions_language
        CHECK (language IN ('en', 'kn', 'hi', 'hinglish')),
    state_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

DROP TRIGGER IF EXISTS trg_chat_sessions_updated_at ON public.chat_sessions;
CREATE TRIGGER trg_chat_sessions_updated_at
    BEFORE UPDATE ON public.chat_sessions
    FOR EACH ROW
    EXECUTE FUNCTION public.set_updated_at();

CREATE INDEX IF NOT EXISTS idx_chat_sessions_updated_at
    ON public.chat_sessions (updated_at DESC);

-- ============================================================================
-- 2. chat_messages
-- Matches SQLite:
--   id TEXT PRIMARY KEY
--   session_id TEXT NOT NULL REFERENCES chat_sessions(id) ON DELETE CASCADE
--   role TEXT NOT NULL
--   content TEXT NOT NULL
--   payload_json TEXT
--   created_at TEXT NOT NULL
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.chat_messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID NOT NULL
        REFERENCES public.chat_sessions(id)
        ON DELETE CASCADE,
    role TEXT NOT NULL
        CONSTRAINT chk_chat_messages_role
        CHECK (role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    payload_json JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_chat_messages_session_created
    ON public.chat_messages (session_id, created_at ASC);

-- ============================================================================
-- 3. health_profile
-- Matches SQLite:
--   id INTEGER PRIMARY KEY CHECK (id = 1)
--   consent_given INTEGER NOT NULL DEFAULT 0
--   data_json TEXT NOT NULL DEFAULT '{}'
--   updated_at TEXT NOT NULL
--
-- Note: Preserves the current single-user singleton design (id = 1).
-- When adding multi-user authentication later, replace CHECK (id = 1) with a
-- per-user `user_id UUID UNIQUE REFERENCES auth.users(id) ON DELETE CASCADE`.
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.health_profile (
    id SMALLINT PRIMARY KEY DEFAULT 1
        CONSTRAINT chk_health_profile_singleton
        CHECK (id = 1),
    consent_given BOOLEAN NOT NULL DEFAULT FALSE,
    data_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

DROP TRIGGER IF EXISTS trg_health_profile_updated_at ON public.health_profile;
CREATE TRIGGER trg_health_profile_updated_at
    BEFORE UPDATE ON public.health_profile
    FOR EACH ROW
    EXECUTE FUNCTION public.set_updated_at();

-- ============================================================================
-- 4. symptom_history
-- Matches SQLite:
--   id TEXT PRIMARY KEY
--   session_id TEXT
--   timestamp TEXT NOT NULL
--   symptoms_json TEXT NOT NULL
--   duration TEXT
--   severity TEXT NOT NULL
--   severity_color TEXT NOT NULL
--   conditions_json TEXT NOT NULL
--   recommendation_json TEXT
--   summary TEXT NOT NULL
--
-- Foreign Key Behavior:
--   Uses ON DELETE SET NULL on session_id to preserve existing app behavior:
--   deleting a chat session keeps the user's symptom history record intact.
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.symptom_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID
        REFERENCES public.chat_sessions(id)
        ON DELETE SET NULL,
    timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    symptoms_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    duration TEXT,
    severity TEXT NOT NULL
        CONSTRAINT chk_symptom_history_severity
        CHECK (severity IN ('Low', 'Moderate', 'High', 'Emergency')),
    severity_color TEXT NOT NULL
        CONSTRAINT chk_symptom_history_severity_color
        CHECK (severity_color IN ('green', 'yellow', 'orange', 'red')),
    conditions_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    recommendation_json JSONB,
    summary TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_symptom_history_timestamp
    ON public.symptom_history (timestamp DESC);

CREATE INDEX IF NOT EXISTS idx_symptom_history_session_id
    ON public.symptom_history (session_id)
    WHERE session_id IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_symptom_history_severity
    ON public.symptom_history (severity);

-- ============================================================================
-- 5. medical_reports
-- Matches SQLite:
--   id TEXT PRIMARY KEY
--   filename TEXT NOT NULL
--   file_type TEXT NOT NULL
--   analysis_json TEXT NOT NULL
--   created_at TEXT NOT NULL
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.medical_reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    filename TEXT NOT NULL,
    file_type TEXT NOT NULL
        CONSTRAINT chk_medical_reports_file_type
        CHECK (file_type IN ('PDF', 'JPG', 'JPEG', 'PNG', 'IMAGE')),
    analysis_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_medical_reports_created_at
    ON public.medical_reports (created_at DESC);

-- ============================================================================
-- Row Level Security (RLS) & Privilege Hardening
-- ============================================================================
-- Enable RLS on every table containing user health, report, or chat data.
ALTER TABLE public.chat_sessions   ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.chat_messages   ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.health_profile  ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.symptom_history ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.medical_reports ENABLE ROW LEVEL SECURITY;

-- Explicitly revoke direct public/client access via PostgREST anon/authenticated
-- roles until Supabase Auth and per-user ownership (`user_id`) are implemented.
REVOKE ALL ON TABLE public.chat_sessions   FROM anon, authenticated;
REVOKE ALL ON TABLE public.chat_messages   FROM anon, authenticated;
REVOKE ALL ON TABLE public.health_profile  FROM anon, authenticated;
REVOKE ALL ON TABLE public.symptom_history FROM anon, authenticated;
REVOKE ALL ON TABLE public.medical_reports FROM anon, authenticated;

-- ============================================================================
-- FUTURE MULTI-USER AUTHENTICATION & RLS BLUEPRINT (DO NOT RUN YET)
-- ============================================================================
-- Before allowing authenticated browser users to query Supabase directly:
--   1. Enable Supabase Auth and authenticate users in the frontend/backend.
--   2. Add `user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE`
--      to chat_sessions, health_profile (replacing CHECK (id = 1) with UNIQUE(user_id)),
--      symptom_history, and medical_reports.
--   3. Grant scoped DML privileges to `authenticated` and add strict ownership
--      policies like the example below (never `USING (true)`):
--
--   CREATE POLICY "Users manage own chat_sessions"
--       ON public.chat_sessions
--       FOR ALL
--       TO authenticated
--       USING (auth.uid() = user_id)
--       WITH CHECK (auth.uid() = user_id);
--
--   CREATE POLICY "Users manage messages in own sessions"
--       ON public.chat_messages
--       FOR ALL
--       TO authenticated
--       USING (
--           EXISTS (
--               SELECT 1 FROM public.chat_sessions s
--               WHERE s.id = chat_messages.session_id
--                 AND s.user_id = auth.uid()
--           )
--       )
--       WITH CHECK (
--           EXISTS (
--               SELECT 1 FROM public.chat_sessions s
--               WHERE s.id = chat_messages.session_id
--                 AND s.user_id = auth.uid()
--           )
--       );
-- ============================================================================

COMMIT;
