"""
Resilient Google Gemini integration for AI HealthMate using the official `google-genai` SDK.

Design guarantees:
- Reads GEMINI_API_KEY and optional GEMINI_MODEL from backend/.env (never exposes key).
- Enforces strict HTTP timeouts and bounded retries with exponential backoff.
- Never overrides deterministic emergency triage, severity levels, or doctor specialty routing.
- Always falls back cleanly (returns None) on any SDK, network, quota, or timeout error.
"""

import logging
import os
import time
from typing import Any, Dict, List, Optional
from dotenv import load_dotenv

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BACKEND_DIR, ".env"))

logger = logging.getLogger("healthmate.gemini")

try:
    from google import genai
    from google.genai import types as genai_types
except ImportError:
    genai = None
    genai_types = None

DEFAULT_GEMINI_MODEL = "gemini-flash-lite-latest"
FALLBACK_GEMINI_MODELS = ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite")
DEFAULT_TIMEOUT_SECONDS = 15.0
DEFAULT_MAX_RETRIES = 2

LANGUAGE_NAMES = {
    "en": "English",
    "kn": "Kannada (ಕನ್ನಡ script)",
    "hi": "Hindi (Devanagari हिन्दी script)",
    "hinglish": "Hinglish (natural Hindi written in Roman/English script)",
}

SYSTEM_INSTRUCTION = (
    "You are AI HealthMate, a calm, empathetic, concise healthcare symptom-checking assistant. "
    "Follow these strict medical safety rules:\n"
    "1. NEVER present a confirmed medical diagnosis and NEVER output statistical percentage confidence scores.\n"
    "2. NEVER prescribe medicines or recommend changing prescription dosages.\n"
    "3. Always respect the deterministic severity level and doctor consultation recommendation provided in context; do not downplay urgency.\n"
    "4. Keep replies clear, reassuring, well-structured (short paragraphs or 2–4 concise bullet points, max ~130 words), and easy to read in a chat bubble.\n"
    "5. Always respond strictly in the requested language."
)

_cached_client = None
_cached_key_hash = None


def get_gemini_model() -> str:
    return (os.getenv("GEMINI_MODEL") or "").strip() or DEFAULT_GEMINI_MODEL


def is_gemini_configured() -> bool:
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    return bool(api_key and genai is not None)


def _get_timeout_seconds() -> float:
    raw = (os.getenv("GEMINI_TIMEOUT_SECONDS") or "").strip()
    try:
        val = float(raw)
        return max(3.0, min(val, 45.0))
    except (ValueError, TypeError):
        return DEFAULT_TIMEOUT_SECONDS


def _get_max_retries() -> int:
    raw = (os.getenv("GEMINI_MAX_RETRIES") or "").strip()
    try:
        val = int(raw)
        return max(0, min(val, 3))
    except (ValueError, TypeError):
        return DEFAULT_MAX_RETRIES


def _sanitize_error(err: Exception) -> str:
    """Strip any accidental key material from error strings before logging."""
    msg = str(err)
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if api_key and api_key in msg:
        msg = msg.replace(api_key, "[REDACTED]")
    return msg[:300]


def _get_client():
    global _cached_client, _cached_key_hash
    if genai is None:
        return None
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        return None

    key_hash = hash((api_key, _get_timeout_seconds()))
    if _cached_client is not None and _cached_key_hash == key_hash:
        return _cached_client

    timeout_ms = int(_get_timeout_seconds() * 1000)
    http_options = (
        genai_types.HttpOptions(timeout=timeout_ms)
        if genai_types is not None and hasattr(genai_types, "HttpOptions")
        else None
    )
    if http_options is not None:
        _cached_client = genai.Client(api_key=api_key, http_options=http_options)
    else:
        _cached_client = genai.Client(api_key=api_key)
    _cached_key_hash = key_hash
    return _cached_client


def _is_retryable(err: Exception) -> bool:
    text = str(err).lower()
    retry_signals = (
        "429",
        "resource_exhausted",
        "rate limit",
        "500",
        "502",
        "503",
        "504",
        "unavailable",
        "timeout",
        "timed out",
        "deadline",
        "connection",
    )
    return any(sig in text for sig in retry_signals)


def _call_gemini(prompt: str) -> Optional[str]:
    client = _get_client()
    if client is None:
        return None

    configured_env_model = (os.getenv("GEMINI_MODEL") or "").strip()
    primary_model = configured_env_model or DEFAULT_GEMINI_MODEL
    # If the user explicitly configured GEMINI_MODEL, respect it strictly;
    # otherwise try resilient Flash-Lite fallbacks if the default alias has a transient 503 spike.
    models_to_try = [primary_model] if configured_env_model else [
        primary_model,
        *[m for m in FALLBACK_GEMINI_MODELS if m != primary_model],
    ]

    max_retries = _get_max_retries()
    config = (
        genai_types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.35,
            max_output_tokens=400,
        )
        if genai_types is not None
        else None
    )

    last_err: Optional[Exception] = None
    for model in models_to_try:
        for attempt in range(max_retries + 1):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=config,
                )
                text = (getattr(response, "text", None) or "").strip()
                if text:
                    return text
                return None
            except Exception as err:
                last_err = err
                if attempt < max_retries and _is_retryable(err):
                    backoff = 0.6 * (2 ** attempt)
                    logger.warning(
                        "Transient Gemini error on %s (attempt %d/%d): %s. Retrying in %.1fs.",
                        model,
                        attempt + 1,
                        max_retries + 1,
                        _sanitize_error(err),
                        backoff,
                    )
                    time.sleep(backoff)
                    continue
                break

    if last_err is not None:
        logger.warning("Gemini request failed; falling back to local engine: %s", _sanitize_error(last_err))
    return None


def generate_symptom_reply(
    user_message: str,
    language: str,
    extracted_symptoms: List[Dict[str, Any]],
    duration: Optional[str],
    reported_severity: Optional[str],
    possible_conditions: List[Dict[str, Any]],
    severity_assessment: Optional[Dict[str, Any]],
    doctor_recommendation: Optional[Dict[str, Any]],
    follow_up_questions: List[Dict[str, Any]],
    profile_considerations: List[str],
    is_symptom_update: bool = False,
) -> Optional[str]:
    """
    Generate an empathetic, language-matched conversational response grounded strictly
    in the deterministic local assessment. Returns None on failure so caller falls back cleanly.
    """
    if not is_gemini_configured():
        return None

    lang_name = LANGUAGE_NAMES.get(language, "English")
    symptom_names = ", ".join(s.get("label", "") for s in extracted_symptoms if s.get("label")) or "None explicitly matched"
    cond_names = ", ".join(f"{c['name']} ({c['likelihood']})" for c in possible_conditions[:3]) or "Pending more details"
    sev_level = severity_assessment.get("level", "Unknown") if severity_assessment else "Not yet assigned"
    doc_spec = doctor_recommendation.get("specialty", "General Physician") if doctor_recommendation else "General Physician"
    doc_urg = doctor_recommendation.get("urgency", "") if doctor_recommendation else ""
    has_followups = bool(follow_up_questions)

    context_lines = [
        f"Requested Response Language: {lang_name}",
        f"User input: {user_message or '(User edited their symptom tags)'}",
        f"Context type: {'Updated symptom tags' if is_symptom_update else 'Symptom conversation'}",
        f"Extracted symptoms: {symptom_names}",
        f"Duration: {duration or 'Not specified'}",
        f"Reported intensity: {reported_severity or 'Not specified'}",
        f"Deterministic severity level: {sev_level}",
        f"Deterministic possible conditions (shown separately in UI cards): {cond_names}",
        f"Deterministic doctor recommendation (shown separately in UI card): {doc_spec} ({doc_urg})",
        f"Interactive follow-up buttons are displayed below this reply: {'Yes' if has_followups else 'No'}",
    ]
    if profile_considerations:
        context_lines.append("Health profile notes: " + "; ".join(profile_considerations[:2]))

    prompt = (
        "\n".join(context_lines)
        + "\n\nWrite a helpful, empathetic chat reply in the requested language:\n"
        "- Acknowledge the user's symptoms warmly.\n"
        "- Briefly summarize what the symptom pattern suggests without repeating every detail already in the UI cards.\n"
        "- Give 2–3 safe, general supportive self-care reminders (non-prescriptive, e.g. hydration, rest, monitoring warning signs).\n"
        + ("- Invite the user to tap or answer the follow-up questions below to refine the assessment.\n" if has_followups else "")
        + "Do NOT diagnose definitively, do NOT mention percentages, and do NOT contradict the deterministic severity or doctor specialty."
    )
    return _call_gemini(prompt)


def generate_general_health_reply(
    user_message: str,
    language: str,
    profile_considerations: List[str],
) -> Optional[str]:
    """
    Handle general/nuanced non-emergency health questions that didn't match the core
    24-symptom lexicon directly. Returns None on failure so caller falls back cleanly.
    """
    if not is_gemini_configured():
        return None

    lang_name = LANGUAGE_NAMES.get(language, "English")
    profile_line = f"\nHealth profile notes: {'; '.join(profile_considerations[:2])}" if profile_considerations else ""
    prompt = (
        f"Requested Response Language: {lang_name}\n"
        f"User message: {user_message}{profile_line}\n\n"
        "Respond empathetically in the requested language. Provide general, safe healthcare guidance "
        "(no confirmed diagnosis, no prescriptions/dosages), and gently ask 1–2 clarifying questions "
        "about any physical symptoms, duration, or severity if relevant."
    )
    return _call_gemini(prompt)


def generate_report_explanation(
    tests: List[Dict[str, Any]],
    abnormal_values: List[Dict[str, Any]],
    language: str = "en",
) -> Optional[str]:
    """
    Generate a plain-language educational explanation strictly from anonymized,
    already-extracted laboratory markers in the requested language.
    - NEVER sends raw report text or personal identifiers (names, phone, DOB, IDs).
    - NEVER allows inventing values, diagnosing, or prescribing.
    - Returns None on failure so caller keeps the deterministic explanation cleanly.
    """
    if not tests or not is_gemini_configured():
        return None

    sanitized_rows = []
    for t in tests[:25]:
        name = str(t.get("name", "")).strip()
        val = str(t.get("observed_value", "")).strip()
        unit = str(t.get("unit", "")).strip()
        ref = str(t.get("reference_range", "")).strip() or "Not specified"
        status = str(t.get("status", "")).strip()
        if name and val:
            sanitized_rows.append(f"- {name}: {val} {unit} (Reference: {ref}) -> {status}")

    if not sanitized_rows:
        return None

    lang_name = LANGUAGE_NAMES.get(language, "English")
    abnormal_count = len(abnormal_values)
    prompt = (
        f"Requested Response Language: {lang_name}\n"
        "An anonymized set of extracted laboratory test results is listed below:\n"
        + "\n".join(sanitized_rows)
        + f"\n\nTotal markers: {len(sanitized_rows)} | Flagged outside reference range: {abnormal_count}\n\n"
        f"Write a clear, calm, plain-language summary STRICTLY in {lang_name} (3–5 short sentences or concise bullet points, max ~140 words):\n"
        "1. Summarize ONLY the exact test names, measured values, and scientific units listed above—NEVER invent, alter, or add any lab numbers or ranges.\n"
        "2. Briefly explain in simple terms what any flagged (High/Low/Borderline) markers measure, or note reassurance if all are within reference range.\n"
        "3. Clearly state that abnormal or borderline lab findings must be interpreted by a qualified doctor alongside clinical history.\n"
        "4. Do NOT diagnose any disease and do NOT prescribe medicines or supplements."
    )
    return _call_gemini(prompt)


def test_gemini_connection() -> Dict[str, Any]:
    """Safe diagnostic helper (never exposes API key)."""
    model = get_gemini_model()
    if not is_gemini_configured():
        return {"ok": False, "configured": False, "model": model, "detail": "GEMINI_API_KEY not configured or google-genai not installed."}
    reply = _call_gemini("Reply with exactly two words: Connection OK")
    if reply:
        return {"ok": True, "configured": True, "model": model, "sample_reply": reply[:80]}
    return {"ok": False, "configured": True, "model": model, "detail": "Gemini call failed; local fallback active."}
