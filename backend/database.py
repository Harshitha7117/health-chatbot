import json
import os
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any, Dict, Iterator, List, Optional

try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except Exception:
    pass


def _get_db_path() -> str:
    env_path = os.getenv("DATABASE_PATH", "").strip()
    if env_path:
        return env_path if os.path.isabs(env_path) else os.path.join(os.path.dirname(__file__), env_path)
    return os.path.join(os.path.dirname(__file__), "healthmate.db")


def _get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(_get_db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


@contextmanager
def db_cursor() -> Iterator[sqlite3.Cursor]:
    conn = _get_conn()
    try:
        yield conn.cursor()
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS chat_sessions (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                language TEXT NOT NULL DEFAULT 'en',
                state_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS chat_messages (
                id TEXT PRIMARY KEY,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                payload_json TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (session_id) REFERENCES chat_sessions(id) ON DELETE CASCADE
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS health_profile (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                consent_given INTEGER NOT NULL DEFAULT 0,
                data_json TEXT NOT NULL DEFAULT '{}',
                updated_at TEXT NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS symptom_history (
                id TEXT PRIMARY KEY,
                session_id TEXT,
                timestamp TEXT NOT NULL,
                symptoms_json TEXT NOT NULL,
                duration TEXT,
                severity TEXT NOT NULL,
                severity_color TEXT NOT NULL,
                conditions_json TEXT NOT NULL,
                recommendation_json TEXT,
                summary TEXT NOT NULL
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS medical_reports (
                id TEXT PRIMARY KEY,
                filename TEXT NOT NULL,
                file_type TEXT NOT NULL,
                analysis_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# --- Sessions & Messages ---

def create_or_get_session(session_id: Optional[str], title: str = "New Health Consultation", language: str = "en") -> Dict[str, Any]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        if session_id:
            cur.execute("SELECT * FROM chat_sessions WHERE id = ?", (session_id,))
            row = cur.fetchone()
            if row:
                return {
                    "id": row["id"],
                    "title": row["title"],
                    "language": row["language"],
                    "state": json.loads(row["state_json"] or "{}"),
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
        cur.execute(
            "INSERT INTO chat_sessions (id, title, language, state_json, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
            (new_id, title, language, json.dumps(initial_state), ts, ts),
        )
        conn.commit()
        return {
            "id": new_id,
            "title": title,
            "language": language,
            "state": initial_state,
            "created_at": ts,
            "updated_at": ts,
        }
    finally:
        conn.close()


def update_session_state(session_id: str, state: Dict[str, Any], title: Optional[str] = None, language: Optional[str] = None) -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        ts = now_iso()
        if title and language:
            cur.execute(
                "UPDATE chat_sessions SET state_json = ?, title = ?, language = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), title, language, ts, session_id),
            )
        elif title:
            cur.execute(
                "UPDATE chat_sessions SET state_json = ?, title = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), title, ts, session_id),
            )
        elif language:
            cur.execute(
                "UPDATE chat_sessions SET state_json = ?, language = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), language, ts, session_id),
            )
        else:
            cur.execute(
                "UPDATE chat_sessions SET state_json = ?, updated_at = ? WHERE id = ?",
                (json.dumps(state), ts, session_id),
            )
        conn.commit()
    finally:
        conn.close()


def save_message(session_id: str, role: str, content: str, payload: Optional[Dict[str, Any]] = None) -> str:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        msg_id = str(uuid.uuid4())
        ts = now_iso()
        cur.execute(
            "INSERT INTO chat_messages (id, session_id, role, content, payload_json, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (msg_id, session_id, role, content, json.dumps(payload) if payload else None, ts),
        )
        cur.execute("UPDATE chat_sessions SET updated_at = ? WHERE id = ?", (ts, session_id))
        conn.commit()
        return msg_id
    finally:
        conn.close()


def list_sessions() -> List[Dict[str, Any]]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT s.*, (SELECT COUNT(*) FROM chat_messages m WHERE m.session_id = s.id) AS message_count
            FROM chat_sessions s
            ORDER BY s.updated_at DESC
            """
        )
        rows = cur.fetchall()
        return [
            {
                "id": r["id"],
                "title": r["title"],
                "language": r["language"],
                "message_count": r["message_count"],
                "created_at": r["created_at"],
                "updated_at": r["updated_at"],
            }
            for r in rows
        ]
    finally:
        conn.close()


def get_session_messages(session_id: str) -> List[Dict[str, Any]]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM chat_messages WHERE session_id = ? ORDER BY created_at ASC",
            (session_id,),
        )
        rows = cur.fetchall()
        result = []
        for r in rows:
            result.append(
                {
                    "id": r["id"],
                    "session_id": r["session_id"],
                    "role": r["role"],
                    "content": r["content"],
                    "payload": json.loads(r["payload_json"]) if r["payload_json"] else None,
                    "timestamp": r["created_at"],
                }
            )
        return result
    finally:
        conn.close()


def get_session_language(session_id: str) -> str:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT language FROM chat_sessions WHERE id = ?", (session_id,))
        row = cur.fetchone()
        return row["language"] if row and row["language"] else "en"
    finally:
        conn.close()


def update_session_language(session_id: str, language: str) -> bool:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "UPDATE chat_sessions SET language = ?, updated_at = ? WHERE id = ?",
            (language, now_iso(), session_id),
        )
        updated = cur.rowcount > 0
        conn.commit()
        return updated
    finally:
        conn.close()


def delete_session(session_id: str) -> bool:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM chat_messages WHERE session_id = ?", (session_id,))
        cur.execute("DELETE FROM chat_sessions WHERE id = ?", (session_id,))
        deleted = cur.rowcount > 0
        conn.commit()
        return deleted
    finally:
        conn.close()


def clear_all_sessions() -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM chat_messages")
        cur.execute("DELETE FROM chat_sessions")
        conn.commit()
    finally:
        conn.close()


# --- Health Profile ---

def get_health_profile() -> Dict[str, Any]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM health_profile WHERE id = 1")
        row = cur.fetchone()
        if not row:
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
        data = json.loads(row["data_json"] or "{}")
        data["consent_given"] = bool(row["consent_given"])
        data["updated_at"] = row["updated_at"]
        return data
    finally:
        conn.close()


def save_health_profile(profile: Dict[str, Any]) -> Dict[str, Any]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        ts = now_iso()
        consent = 1 if profile.get("consent_given") else 0
        payload = {
            "name": profile.get("name", ""),
            "age": profile.get("age", ""),
            "gender": profile.get("gender", ""),
            "existing_conditions": profile.get("existing_conditions", []),
            "allergies": profile.get("allergies", []),
            "current_medications": profile.get("current_medications", []),
            "medical_history": profile.get("medical_history", ""),
        }
        cur.execute(
            """
            INSERT INTO health_profile (id, consent_given, data_json, updated_at)
            VALUES (1, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                consent_given = excluded.consent_given,
                data_json = excluded.data_json,
                updated_at = excluded.updated_at
            """,
            (consent, json.dumps(payload), ts),
        )
        conn.commit()
        payload["consent_given"] = bool(consent)
        payload["updated_at"] = ts
        return payload
    finally:
        conn.close()


def clear_health_profile() -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM health_profile WHERE id = 1")
        conn.commit()
    finally:
        conn.close()


# --- Symptom History ---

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
    conn = _get_conn()
    try:
        cur = conn.cursor()
        rec_id = record_id or str(uuid.uuid4())
        ts = now_iso()
        cur.execute(
            """
            INSERT INTO symptom_history (
                id, session_id, timestamp, symptoms_json, duration, severity,
                severity_color, conditions_json, recommendation_json, summary
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                timestamp = excluded.timestamp,
                symptoms_json = excluded.symptoms_json,
                duration = excluded.duration,
                severity = excluded.severity,
                severity_color = excluded.severity_color,
                conditions_json = excluded.conditions_json,
                recommendation_json = excluded.recommendation_json,
                summary = excluded.summary
            """,
            (
                rec_id,
                session_id,
                ts,
                json.dumps(symptoms),
                duration,
                severity,
                severity_color,
                json.dumps(conditions),
                json.dumps(recommendation) if recommendation else None,
                summary,
            ),
        )
        conn.commit()
        return rec_id
    finally:
        conn.close()


def list_symptom_history() -> List[Dict[str, Any]]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM symptom_history ORDER BY timestamp DESC")
        rows = cur.fetchall()
        return [
            {
                "id": r["id"],
                "session_id": r["session_id"],
                "timestamp": r["timestamp"],
                "symptoms": json.loads(r["symptoms_json"]),
                "duration": r["duration"],
                "severity": r["severity"],
                "severity_color": r["severity_color"],
                "possible_conditions": json.loads(r["conditions_json"]),
                "doctor_recommendation": json.loads(r["recommendation_json"]) if r["recommendation_json"] else None,
                "summary": r["summary"],
            }
            for r in rows
        ]
    finally:
        conn.close()


def delete_symptom_history(record_id: str) -> bool:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM symptom_history WHERE id = ?", (record_id,))
        deleted = cur.rowcount > 0
        conn.commit()
        return deleted
    finally:
        conn.close()


def clear_symptom_history() -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM symptom_history")
        conn.commit()
    finally:
        conn.close()


# --- Medical Reports ---

def save_report_analysis(filename: str, file_type: str, analysis: Dict[str, Any]) -> str:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        rep_id = str(uuid.uuid4())
        ts = now_iso()
        analysis["id"] = rep_id
        analysis["created_at"] = ts
        cur.execute(
            "INSERT INTO medical_reports (id, filename, file_type, analysis_json, created_at) VALUES (?, ?, ?, ?, ?)",
            (rep_id, filename, file_type, json.dumps(analysis), ts),
        )
        conn.commit()
        return rep_id
    finally:
        conn.close()


def list_reports() -> List[Dict[str, Any]]:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM medical_reports ORDER BY created_at DESC")
        rows = cur.fetchall()
        return [json.loads(r["analysis_json"]) for r in rows]
    finally:
        conn.close()


def delete_report(report_id: str) -> bool:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM medical_reports WHERE id = ?", (report_id,))
        deleted = cur.rowcount > 0
        conn.commit()
        return deleted
    finally:
        conn.close()


def clear_all_reports() -> None:
    conn = _get_conn()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM medical_reports")
        conn.commit()
    finally:
        conn.close()

