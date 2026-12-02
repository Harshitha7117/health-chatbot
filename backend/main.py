import logging
import os
import re
import sys
from contextlib import asynccontextmanager
from typing import Optional
from dotenv import load_dotenv

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

load_dotenv(os.path.join(BACKEND_DIR, ".env"))

from fastapi import FastAPI, File, Form, HTTPException, Query, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

try:
    from .analyzer import run_assessment
    from .database import (
        clear_all_reports,
        clear_all_sessions,
        clear_health_profile,
        clear_symptom_history,
        create_or_get_session,
        delete_report,
        delete_session,
        delete_symptom_history,
        get_health_profile,
        get_session_language,
        get_session_messages,
        init_db,
        list_reports,
        list_sessions,
        list_symptom_history,
        now_iso,
        save_health_profile,
        save_message,
        save_report_analysis,
        save_symptom_history,
        update_session_language,
        update_session_state,
    )
    from .knowledge_base import DISEASE_DATABASE, MEDICINE_DATABASE, SYMPTOM_CATALOG
    from .i18n_backend import REPORT_NOTES_I18N, get_symptom_label, localize_disease, localize_medicine, normalize_lang
    from .models import (
        ChatRequest,
        ChatResponse,
        HealthProfileIn,
        HealthProfileOut,
        ReportAnalysisOut,
        SessionLanguageUpdate,
        SymptomUpdateRequest,
    )
    from .gemini_service import get_gemini_model, is_gemini_configured
    from .report_parser import analyze_medical_report
except ImportError:
    from analyzer import run_assessment
    from database import (
        clear_all_reports,
        clear_all_sessions,
        clear_health_profile,
        clear_symptom_history,
        create_or_get_session,
        delete_report,
        delete_session,
        delete_symptom_history,
        get_health_profile,
        get_session_language,
        get_session_messages,
        init_db,
        list_reports,
        list_sessions,
        list_symptom_history,
        now_iso,
        save_health_profile,
        save_message,
        save_report_analysis,
        save_symptom_history,
        update_session_language,
        update_session_state,
    )
    from knowledge_base import DISEASE_DATABASE, MEDICINE_DATABASE, SYMPTOM_CATALOG
    from i18n_backend import REPORT_NOTES_I18N, get_symptom_label, localize_disease, localize_medicine, normalize_lang
    from models import (
        ChatRequest,
        ChatResponse,
        HealthProfileIn,
        HealthProfileOut,
        ReportAnalysisOut,
        SessionLanguageUpdate,
        SymptomUpdateRequest,
    )
    from gemini_service import get_gemini_model, is_gemini_configured
    from report_parser import analyze_medical_report

logger = logging.getLogger("healthmate")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AI HealthMate – Healthcare Symptoms Checker API",
    version="1.0.0",
    description="Backend REST API for the AI HealthMate single-page healthcare chatbot.",
    lifespan=lifespan,
)

cors_origins_env = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000,http://127.0.0.1:3000",
)
allowed_origins = [o.strip() for o in cors_origins_env.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error on %s %s: %s", request.method, request.url.path, exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred while processing your request."},
    )


@app.get("/")
def root():
    return {
        "service": "AI HealthMate – Healthcare Symptoms Checker API",
        "status": "online",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
        "api_health": "/api/health",
    }


@app.get("/health")
@app.get("/api/health")
def health_check():
    gemini_ready = is_gemini_configured()
    return {
        "status": "online",
        "service": "AI HealthMate API",
        "version": "1.0.0",
        "ai_engine": "gemini+local" if gemini_ready else "local",
        "gemini_configured": gemini_ready,
        "gemini_model": get_gemini_model() if gemini_ready else None,
        "timestamp": now_iso(),
    }


def _derive_session_title(message: str, extracted_symptoms: list, current_title: str) -> str:
    if current_title and current_title != "New Health Consultation":
        return current_title
    if extracted_symptoms:
        labels = [s["label"] for s in extracted_symptoms[:3]]
        return " & ".join(labels)
    cleaned = message.strip().replace("\n", " ")
    return (cleaned[:44] + "…") if len(cleaned) > 45 else (cleaned or "Health Consultation")


@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    if not req.message or not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    lang = normalize_lang(req.language)
    session = create_or_get_session(req.session_id, language=lang)
    session_id = session["id"]

    # Persist user message
    save_message(session_id, "user", req.message.strip())

    # Use provided profile context or fallback to consented stored profile
    profile_ctx = None
    if req.profile_context and req.profile_context.consent_given:
        profile_ctx = req.profile_context.model_dump()
    else:
        stored_profile = get_health_profile()
        if stored_profile.get("consent_given"):
            profile_ctx = stored_profile

    result, new_state = run_assessment(
        message=req.message.strip(),
        state=session["state"],
        language=lang,
        profile_context=profile_ctx,
        question_id=req.question_id,
        follow_up_field=req.follow_up_field,
        follow_up_answer=req.follow_up_answer,
    )

    saved_history_id = None
    if result.get("should_save_history") and result.get("severity_assessment"):
        symptom_labels = [s["label"] for s in result["extracted_symptoms"]]
        if not symptom_labels and result["is_emergency"]:
            symptom_labels = ["Emergency Warning Sign"]
        saved_history_id = save_symptom_history(
            session_id=session_id,
            symptoms=symptom_labels,
            duration=result.get("duration"),
            severity=result["severity_assessment"]["level"],
            severity_color=result["severity_assessment"]["color"],
            conditions=result["possible_conditions"],
            recommendation=result["doctor_recommendation"],
            summary=result["reply"].split("\n")[0][:240],
            record_id=new_state.get("history_record_id"),
        )
        new_state["history_record_id"] = saved_history_id

    title = _derive_session_title(req.message, result["extracted_symptoms"], session["title"])
    update_session_state(session_id, new_state, title=title, language=lang)

    ts = now_iso()
    payload = {
        "is_emergency": result["is_emergency"],
        "extracted_symptoms": result["extracted_symptoms"],
        "duration": result["duration"],
        "reported_severity": result["reported_severity"],
        "follow_up_questions": result["follow_up_questions"],
        "possible_conditions": result["possible_conditions"],
        "symptom_relationships": result["symptom_relationships"],
        "severity_assessment": result["severity_assessment"],
        "doctor_recommendation": result["doctor_recommendation"],
        "medicine_info": result["medicine_info"],
        "disease_info": result["disease_info"],
        "profile_considerations": result["profile_considerations"],
        "assessment_saved_id": saved_history_id,
        "disclaimer": result["disclaimer"],
    }
    msg_id = save_message(session_id, "assistant", result["reply"], payload=payload)

    return ChatResponse(
        session_id=session_id,
        session_title=title,
        message_id=msg_id,
        language=lang,
        reply=result["reply"],
        timestamp=ts,
        **payload,
    )


@app.post("/api/chat/update-symptoms", response_model=ChatResponse)
def update_symptoms_endpoint(req: SymptomUpdateRequest):
    lang = normalize_lang(req.language)
    session = create_or_get_session(req.session_id, language=lang)
    session_id = session["id"]

    profile_ctx = None
    if req.profile_context and req.profile_context.consent_given:
        profile_ctx = req.profile_context.model_dump()
    else:
        stored_profile = get_health_profile()
        if stored_profile.get("consent_given"):
            profile_ctx = stored_profile

    result, new_state = run_assessment(
        message="",
        state=session["state"],
        language=lang,
        profile_context=profile_ctx,
        override_symptoms=req.symptoms,
        override_duration=req.duration,
        override_severity=req.severity_hint,
    )

    saved_history_id = None
    if result.get("should_save_history") and result.get("severity_assessment"):
        symptom_labels = [s["label"] for s in result["extracted_symptoms"]]
        saved_history_id = save_symptom_history(
            session_id=session_id,
            symptoms=symptom_labels,
            duration=result.get("duration"),
            severity=result["severity_assessment"]["level"],
            severity_color=result["severity_assessment"]["color"],
            conditions=result["possible_conditions"],
            recommendation=result["doctor_recommendation"],
            summary=f"Updated assessment for: {', '.join(symptom_labels)}"[:240],
            record_id=new_state.get("history_record_id"),
        )
        new_state["history_record_id"] = saved_history_id

    title = _derive_session_title("Updated Symptoms", result["extracted_symptoms"], session["title"])
    update_session_state(session_id, new_state, title=title, language=lang)

    ts = now_iso()
    payload = {
        "is_emergency": result["is_emergency"],
        "extracted_symptoms": result["extracted_symptoms"],
        "duration": result["duration"],
        "reported_severity": result["reported_severity"],
        "follow_up_questions": result["follow_up_questions"],
        "possible_conditions": result["possible_conditions"],
        "symptom_relationships": result["symptom_relationships"],
        "severity_assessment": result["severity_assessment"],
        "doctor_recommendation": result["doctor_recommendation"],
        "medicine_info": result["medicine_info"],
        "disease_info": result["disease_info"],
        "profile_considerations": result["profile_considerations"],
        "assessment_saved_id": saved_history_id,
        "disclaimer": result["disclaimer"],
    }
    msg_id = save_message(session_id, "assistant", result["reply"], payload=payload)

    return ChatResponse(
        session_id=session_id,
        session_title=title,
        message_id=msg_id,
        language=lang,
        reply=result["reply"],
        timestamp=ts,
        **payload,
    )


# --- Sessions & Chat History ---

@app.get("/api/sessions")
def get_sessions():
    return {"sessions": list_sessions()}


@app.get("/api/sessions/{session_id}/messages")
def get_messages(session_id: str):
    return {
        "session_id": session_id,
        "language": get_session_language(session_id),
        "messages": get_session_messages(session_id),
    }


@app.patch("/api/sessions/{session_id}/language")
def set_session_language(session_id: str, payload: SessionLanguageUpdate):
    lang = normalize_lang(payload.language)
    updated = update_session_language(session_id, lang)
    return {"updated": updated, "session_id": session_id, "language": lang}


@app.delete("/api/sessions/{session_id}")
def remove_session(session_id: str):
    deleted = delete_session(session_id)
    return {"deleted": deleted, "session_id": session_id}


@app.delete("/api/sessions")
def remove_all_sessions():
    clear_all_sessions()
    return {"cleared": True}


# --- Symptom Catalog (for editing symptom tags) ---

@app.get("/api/symptoms/catalog")
def get_symptom_catalog(lang: str = Query(default="en", description="Language code (en, kn, hi, hinglish)")):
    l = normalize_lang(lang)
    return {
        "symptoms": [
            {
                "id": s["id"],
                "label": get_symptom_label(s["id"], s["label"], l),
                "category": s["category"],
            }
            for s in SYMPTOM_CATALOG
        ]
    }


# --- Medical Report Understanding ---

def _sanitize_filename(raw_filename: Optional[str], max_length: int = 150) -> str:
    base = os.path.basename((raw_filename or "").replace("\\", "/"))
    cleaned = re.sub(r"[\x00-\x1f\x7f]+", "", base).strip()
    if not cleaned:
        return "medical_report"
    if len(cleaned) > max_length:
        if "." in cleaned:
            stem, ext = cleaned.rsplit(".", 1)
            ext_part = "." + ext[:16]
            stem_max = max(1, max_length - len(ext_part))
            cleaned = stem[:stem_max] + ext_part
        else:
            cleaned = cleaned[:max_length]
    return cleaned or "medical_report"


@app.post("/api/reports/analyze", response_model=ReportAnalysisOut)
async def analyze_report_endpoint(
    file: UploadFile = File(...),
    manual_text: Optional[str] = Form(default=None),
    session_id: Optional[str] = Form(default=None),
    language: str = Form(default="en"),
):
    lang = normalize_lang(language)
    filename = _sanitize_filename(file.filename)
    ext = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
    allowed_exts = {"pdf", "jpg", "jpeg", "png"}
    if ext not in allowed_exts:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Please upload a PDF, JPG, or PNG medical report.",
        )

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(file_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File exceeds 10 MB size limit.")

    # Validate file magic bytes to prevent spoofed file extensions
    is_valid_signature = (
        (ext == "pdf" and file_bytes[:5] == b"%PDF-")
        or (ext in {"jpg", "jpeg"} and file_bytes[:3] == b"\xff\xd8\xff")
        or (ext == "png" and file_bytes[:8] == b"\x89PNG\r\n\x1a\n")
    )
    if not is_valid_signature:
        raise HTTPException(
            status_code=400,
            detail="File content does not match a valid PDF, JPG, or PNG format.",
        )

    try:
        analysis = analyze_medical_report(
            filename=filename,
            content_type=file.content_type or "",
            file_bytes=file_bytes,
            manual_text=manual_text,
            language=lang,
        )
    except ValueError as err:
        raise HTTPException(status_code=400, detail=str(err)) from err
    save_report_analysis(filename, analysis["file_type"], analysis)

    # Always persist report analysis into either the active session or a newly created session
    normalized_session_id = (session_id or "").strip() or None
    session = create_or_get_session(normalized_session_id, title=f"Report: {filename}", language=lang)
    analysis["session_id"] = session["id"]
    save_message(
        session["id"],
        "user",
        REPORT_NOTES_I18N["upload_user_msg"][lang].format(filename=filename),
    )
    save_message(
        session["id"],
        "assistant",
        analysis["extracted_summary"],
        payload={"report_analysis": analysis, "disclaimer": analysis["disclaimer"]},
    )

    return ReportAnalysisOut(**analysis)


@app.get("/api/reports")
def get_reports():
    return {"reports": list_reports()}


@app.delete("/api/reports/{report_id}")
def remove_report(report_id: str):
    deleted = delete_report(report_id)
    return {"deleted": deleted, "id": report_id}


@app.delete("/api/reports")
def remove_all_reports():
    clear_all_reports()
    return {"cleared": True}


# --- Medicine Information ---

@app.get("/api/medicines")
def search_medicines(
    q: str = Query(default="", description="Medicine search query"),
    lang: str = Query(default="en", description="Language code (en, kn, hi, hinglish)"),
):
    query = q.strip().lower()
    l = normalize_lang(lang)
    localized_all = [localize_medicine(m, l) for m in MEDICINE_DATABASE]
    if not query:
        items = localized_all
    else:
        items = [
            loc
            for raw, loc in zip(MEDICINE_DATABASE, localized_all)
            if query in raw["name"].lower()
            or query in raw["generic_name"].lower()
            or query in raw["category"].lower()
            or query in loc["category"].lower()
            or any(query in u.lower() for u in raw["general_uses"])
            or any(query in u.lower() for u in loc["general_uses"])
        ]
    return {"medicines": items, "total": len(items)}


# --- Disease Information Hub ---

@app.get("/api/diseases")
def search_diseases(
    q: str = Query(default="", description="Disease search query"),
    lang: str = Query(default="en", description="Language code (en, kn, hi, hinglish)"),
):
    query = q.strip().lower()
    l = normalize_lang(lang)
    localized_all = [localize_disease(d, l) for d in DISEASE_DATABASE]
    if not query:
        items = localized_all
    else:
        items = [
            loc
            for raw, loc in zip(DISEASE_DATABASE, localized_all)
            if query in raw["name"].lower()
            or query in loc["name"].lower()
            or query in raw["category"].lower()
            or query in raw["overview"].lower()
            or query in loc["overview"].lower()
            or any(query in s.lower() for s in raw["symptoms"])
            or any(query in s.lower() for s in loc["symptoms"])
        ]
    return {"diseases": items, "total": len(items)}


# --- Personal Health Profile ---

@app.get("/api/profile", response_model=HealthProfileOut)
def get_profile():
    return HealthProfileOut(**get_health_profile())


@app.put("/api/profile", response_model=HealthProfileOut)
def update_profile(profile: HealthProfileIn):
    if not profile.consent_given:
        raise HTTPException(
            status_code=400,
            detail="Explicit consent is required before saving sensitive personal health information.",
        )
    saved = save_health_profile(profile.model_dump())
    return HealthProfileOut(**saved)


@app.delete("/api/profile")
def remove_profile():
    clear_health_profile()
    return {"deleted": True}


# --- Symptom History Tracking ---

@app.get("/api/history")
def get_symptom_history():
    return {"history": list_symptom_history()}


@app.delete("/api/history/{record_id}")
def remove_history_item(record_id: str):
    deleted = delete_symptom_history(record_id)
    return {"deleted": deleted, "id": record_id}


@app.delete("/api/history")
def remove_all_history():
    clear_symptom_history()
    return {"cleared": True}
