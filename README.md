# AI HealthMate

**AI-Powered Healthcare Symptoms Checker & Medical Report Understanding Chatbot**

[![Frontend: React + Vite](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Vite%206-0284c7?style=flat-square)](https://react.dev/)
[![Styling: Tailwind CSS](https://img.shields.io/badge/Styling-Tailwind%20CSS%203-0d9488?style=flat-square)](https://tailwindcss.com/)
[![Backend: FastAPI](https://img.shields.io/badge/Backend-FastAPI%20%2B%20Python-059669?style=flat-square)](https://fastapi.tiangolo.com/)
[![Database: SQLite](https://img.shields.io/badge/Database-SQLite-475569?style=flat-square)](https://www.sqlite.org/)
[![AI: Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini%20(google--genai)-2563eb?style=flat-square)](https://ai.google.dev/)
[![OCR: RapidOCR + pypdf](https://img.shields.io/badge/OCR-RapidOCR%20%2B%20pypdf%20%2B%20pypdfium2-7c3aed?style=flat-square)](https://github.com/RapidAI/RapidOCR)

AI HealthMate is a single-page conversational healthcare assistant inspired by modern minimal chat interfaces. All 13 healthcare capabilities—including symptom analysis, follow-up questioning, multi-condition exploration, emergency triage, medical report OCR, multilingual support, voice interaction, medicine and disease lookup, personal health profile, and symptom history—are accessible from a single chat workspace via lightweight contextual drawers and modals.

---

## Table of Contents

1. [Problem Statement](#1-problem-statement)
2. [Project Objectives](#2-project-objectives)
3. [Key Features](#3-key-features)
4. [Technology Stack](#4-technology-stack)
5. [System Architecture](#5-system-architecture)
6. [Application Workflow](#6-application-workflow)
7. [Project Folder Structure](#7-project-folder-structure)
8. [Installation and Setup (Windows)](#8-installation-and-setup-windows)
9. [Environment Configuration](#9-environment-configuration)
10. [API Documentation](#10-api-documentation)
11. [Database](#11-database)
12. [Medical Report OCR Pipeline](#12-medical-report-ocr-pipeline)
13. [Multilingual and Voice Support](#13-multilingual-and-voice-support)
14. [AI and Safety Mechanisms](#14-ai-and-safety-mechanisms)
15. [Testing and Verification](#15-testing-and-verification)
16. [Limitations](#16-limitations)
17. [Future Enhancements](#17-future-enhancements)
18. [Disclaimer](#18-disclaimer)
19. [Contributors and Acknowledgements](#19-contributors-and-acknowledgements)

---

## 1. Problem Statement

Patients and caregivers frequently struggle when trying to make sense of early physical symptoms or laboratory reports before seeing a physician:

- **Unstructured, overwhelming search results:** Generic web searches often produce alarming or contradictory information without accounting for how multiple symptoms relate to one another.
- **Difficult-to-read laboratory reports:** Lab PDFs and printed report photos contain technical markers, abbreviations, and numeric ranges that non-clinicians find difficult to interpret.
- **Language and accessibility barriers:** Many users prefer communicating in regional languages (such as Kannada, Hindi, or Hinglish) or speaking rather than typing medical terms in English.
- **Safety risks in purely generative AI chatbots:** Relying solely on an LLM for urgent triage or medical report interpretation risks missed emergencies, hallucinated lab values, or inappropriate diagnostic claims.

**AI HealthMate addresses these challenges** with a hybrid architecture: deterministic clinical logic handles symptom extraction, emergency red-flag detection, severity classification, reference-range evaluation, and doctor specialty routing, while Google Gemini provides empathetic, plain-language explanations in the user's chosen language—with automatic local fallback if Gemini is unavailable.

---

## 2. Project Objectives

- Deliver all 13 healthcare assistance capabilities inside a clean, responsive, single-page chatbot interface without multi-page clutter.
- Combine deterministic clinical safety rules with conversational AI explanations so urgent symptoms never depend on external API availability.
- Enable automated extraction and plain-language interpretation of laboratory reports from images and normal or scanned PDFs without sending patient PII to external LLMs.
- Provide end-to-end multilingual support across English, Kannada, Hindi, and Hinglish alongside browser-based speech-to-text and text-to-speech controls.
- Persist chat sessions, language preferences, medical reports, consent-gated health profiles, and symptom history locally in SQLite.

---

## 3. Key Features

All 13 features are implemented across the React frontend and FastAPI backend:

| # | Feature | Implementation Summary |
| :-: | :--- | :--- |
| 1 | **Smart Symptom Analysis** | Extracts natural-language symptoms across a 24-symptom multilingual lexicon (`backend/knowledge_base.py`, `backend/analyzer.py`), detects duration and intensity, and displays editable tags (`SymptomTags.jsx`) with inline re-analysis via `POST /api/chat/update-symptoms`. |
| 2 | **Multi-Disease Prediction** | Evaluates weighted symptom combinations across 18 condition profiles and presents top possible conditions with qualitative likelihood categories (`Higher possibility`, `Moderate`, `Low`), reasoning, and associated symptoms—never definitive diagnoses or percentage scores (`DiseaseResults.jsx`). |
| 3 | **Follow-up Question Generation** | Dynamically selects relevant unanswered follow-up questions (duration, severity, pattern, neurological/respiratory/GI/fatigue context) with structured quick-reply buttons (`question_id`, `follow_up_field`, `follow_up_answer`). Supports `"None of these"` without false symptom extraction and locks buttons after submission (`FollowUpQuestions.jsx`). |
| 4 | **Symptom Relationship Analysis** | Maps co-occurring symptoms across 11 defined clinical pairs (plus condition-guided fallback associations) to explain how combined symptoms narrow possibilities (`SymptomRelationships.jsx`). |
| 5 | **Severity Prediction** | Deterministic four-level triage (`Low`, `Moderate`, `High`, `Emergency`) with color-coded badges (`SeverityBadge.jsx`), tailored immediate actions, and instant emergency override for red-flag phrases and high-risk symptom combinations. |
| 6 | **Medical Report Understanding and OCR** | Supports JPG, JPEG, PNG, text-based PDFs, scanned PDFs, and multi-page PDFs (up to 12 pages, 10 MB) using `pypdf`, `pypdfium2`, `RapidOCR`, optional Tesseract OCR, and OpenCV blur detection. Extracts up to 27 common lab markers, compares against printed or standard clinical ranges (`Normal`, `High`, `Low`, `Borderline`), persists reports in SQLite, and generates privacy-safe plain-language explanations (`ReportUploader.jsx`, `ReportAnalysisCard.jsx`). |
| 7 | **Multilingual Chatbot** | End-to-end localization for **English (`en`)**, **Kannada (`kn`)**, **Hindi (`hi`)**, and **Hinglish (`hinglish`)** covering 218 UI translation keys (`frontend/src/utils/i18n.js`), structured backend payloads (`backend/i18n_backend.py`), and Gemini replies. Persists language in `localStorage` and per-session in SQLite while preserving historical messages verbatim. |
| 8 | **Voice-Based Interaction** | Browser Web Speech API speech-to-text (`VoiceInput.jsx`) with microphone permission checks, live interim transcription, append-only transcript insertion (preserving existing typed text), and duplicate-chunk prevention; plus text-to-speech (`frontend/src/utils/speech.js`) that speaks concise natural summaries, prevents overlapping audio, persists auto-speak in `localStorage`, and warns honestly when Kannada/Hindi browser voices are absent. |
| 9 | **Medicine Information** | Searchable drawer (`MedicineInfoPanel.jsx`) and in-chat query detection covering 14 common medicines with general uses, side effects, precautions, interactions, doctor-consultation triggers, and educational disclaimers (generic/brand names preserved; strictly non-prescriptive). |
| 10 | **Disease Information Hub** | Searchable drawer (`DiseaseInfoPanel.jsx`) covering 12 common health conditions with overview, causes, symptoms, risk factors, prevention, treatment approaches, warning signs, and one-click **"Discuss in Chat"** support across all 4 languages. |
| 11 | **Doctor Consultation Recommendation** | Routes users to appropriate specialties (`General Physician`, `Cardiologist`, `Dermatologist`, `Neurologist`, `Gastroenterologist`, `Gynecologist`, or `Emergency Medicine / Nearest ER`) with urgency timelines and clinical reasoning (`DoctorRecommendation.jsx`). |
| 12 | **Personal Health Profile** | Consent-gated drawer (`HealthProfileModal.jsx`) storing optional name, age, gender, existing conditions, allergies, current medications, and medical history in SQLite (`PUT /api/profile` enforces `consent_given=true`). Influences risk-aware safety notes in symptom assessments. |
| 13 | **Symptom History Tracking** | Automatically saves symptom assessments with UTC timestamps, severity badges, conditions, and recommendations (`SymptomHistoryPanel.jsx`). Supports expandable details, jumping back to the original chat session, individual deletion, confirmed clear-all, and loading/error/empty states. |

---

## 4. Technology Stack

| Layer | Technologies Used |
| :--- | :--- |
| **Frontend** | React 18 (`react`, `react-dom`), Vite 6 (`vite`, `@vitejs/plugin-react`), Tailwind CSS 3 (`tailwindcss`, `postcss`, `autoprefixer`), Axios `1.7.9`, Lucide React `0.469.0` |
| **Backend** | Python 3.10+, FastAPI (`>=0.115.0`), Uvicorn (`>=0.30.0`), Pydantic v2 (`>=2.0.0`), `python-multipart`, `python-dotenv` |
| **Database** | SQLite (`sqlite3` standard library) with foreign key enforcement (`PRAGMA foreign_keys = ON`) |
| **AI / LLM Integration** | Official Google GenAI Python SDK (`google-genai>=1.0.0`), default model `gemini-flash-lite-latest` with fallback aliases (`gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`) and deterministic local engine fallback |
| **OCR & Document Processing** | `pypdf` (text-layer PDFs), `pypdfium2` (PDF-to-image rendering), `rapidocr-onnxruntime` (ONNX OCR engine), `Pillow` (image handling), `opencv-python` (Laplacian blur check), `pytesseract` (optional Tesseract hook) |
| **Speech & Voice** | Browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition` and `window.speechSynthesis`) |

---

## 5. System Architecture

AI HealthMate separates conversational UX, deterministic clinical logic, persistent local storage, OCR document parsing, and optional LLM language generation cleanly across its layers:

```mermaid
flowchart TD
    User["User (Browser: Text, Voice, Report Upload)"] --> UI["React + Vite + Tailwind Single-Page Chatbot"]
    UI -->|"Web Speech API (STT / TTS)"| Voice["VoiceInput.jsx & speech.js"]
    UI -->|"Axios REST / Multipart"| API["FastAPI Backend (backend/main.py)"]

    subgraph Backend["FastAPI Backend Pipeline"]
        API --> Analyzer["Clinical Engine (backend/analyzer.py)"]
        API --> ReportParser["OCR & Lab Parser (backend/report_parser.py)"]
        API --> Catalogs["Catalogs & Localization (knowledge_base.py, i18n_backend.py)"]

        Analyzer --> Emergency{"Emergency Red-Flag Check"}
        Emergency -->|"Emergency Detected (Bypasses LLM)"| DeterministicOut["Deterministic Emergency Response"]
        Emergency -->|"Non-Emergency"| Scoring["Deterministic Symptoms, Conditions, Severity & Doctor Routing"]
        Scoring --> Gemini["Gemini Service (backend/gemini_service.py)"]
        Gemini -->|"Success"| FinalReply["Empathetic Localized Reply + Structured Cards"]
        Gemini -->|"Timeout / Error / No Key"| LocalFallback["Deterministic Local Reply Fallback"]

        ReportParser --> PDFText["pypdf (Text PDF Pages)"]
        ReportParser --> OCR["pypdfium2 + RapidOCR + OpenCV Blur Check"]
        PDFText --> LabParse["27-Marker Lab Extractor & Range Evaluator"]
        OCR --> LabParse
        LabParse -->|"Anonymized Lab Markers Only (No PII)"| Gemini
    end

    API <--> DB[("SQLite Database (backend/healthmate.db)")]
    Gemini <-->|"google-genai SDK"| GeminiAPI["Google Gemini API"]
```

---

## 6. Application Workflow

1. **Describe Symptoms (Text or Voice):** From the welcome screen or active chat, the user types symptoms, picks an example prompt, or records via the microphone (`VoiceInput.jsx`, which appends finalized speech to any existing typed text).
2. **Interactive Follow-Up & Refinement:** The backend extracts symptoms, duration, and intensity, runs deterministic emergency checks first, and returns structured follow-up chips. Selecting an option submits structured metadata (`question_id`, `follow_up_field`, `follow_up_answer`) and locks the previous question card. Users can also edit symptom tags directly to recalculate.
3. **Structured Clinical Guidance:** Each assessment displays color-coded severity, possible health conditions (non-diagnostic), symptom relationships, doctor specialty recommendations, profile safety considerations (if consented), and a conversational summary.
4. **Medical Report Upload & Explanation:** Clicking the paperclip icon or **Medical Reports** opens `ReportUploader.jsx`. Uploading a PDF, JPG, or PNG runs text extraction/OCR, evaluates recognized markers against reference ranges, stores the analysis in SQLite, appends a structured `ReportAnalysisCard` to the active chat session, and provides a plain-language explanation.
5. **Multilingual & Voice Controls:** Switching between English, Kannada, Hindi, and Hinglish updates all UI labels, persists to `localStorage`, and syncs the active chat session via `PATCH /api/sessions/{session_id}/language` without altering previous messages. Clicking **Listen** or enabling **Auto-speak** reads a concise spoken summary aloud (with a Stop button and honest warning if a Kannada/Hindi browser voice is not installed).
6. **Health Profile, History & Reference Hubs:** Users open **My Health Profile**, **Symptom History**, **Medicine Information**, **Disease Information**, or **Settings** in slide-over drawers/modals without leaving the chat page.

### Interface Screenshots

*(No screenshot assets are currently stored in the repository. Add screenshots to `docs/screenshots/` and link them below before publishing.)*

- `[Screenshot Placeholder: Main Single-Page Chatbot & Welcome Screen]`
- `[Screenshot Placeholder: Structured Symptom Analysis, Severity Badge & Follow-Up Questions]`
- `[Screenshot Placeholder: Medical Report Uploader & Lab Analysis Card]`
- `[Screenshot Placeholder: Multilingual Interface (Kannada / Hindi / Hinglish)]`

---

## 7. Project Folder Structure

```text
healthcarechatbot/
├── README.md
├── backend/
│   ├── __init__.py
│   ├── .env.example              # Environment variable template (never commit .env)
│   ├── analyzer.py               # Symptom extraction, emergency override, triage, scoring
│   ├── database.py               # SQLite schema initialization & CRUD helpers
│   ├── gemini_service.py         # Resilient google-genai client, retries, timeouts, fallback
│   ├── i18n_backend.py           # Localized clinical copy (en, kn, hi, hinglish)
│   ├── knowledge_base.py         # 24 symptoms, 18 conditions, 14 medicines, 12 diseases, 27 lab ranges
│   ├── main.py                   # FastAPI app, CORS, validation, all REST routes
│   ├── models.py                 # Pydantic request/response schemas
│   ├── report_parser.py          # PDF/image OCR pipeline, blur detection, lab value parser
│   └── requirements.txt          # Python backend dependencies
└── frontend/
    ├── .env.example              # Frontend API URL template
    ├── index.html
    ├── package.json
    ├── package-lock.json
    ├── postcss.config.js
    ├── tailwind.config.js
    ├── vite.config.js
    └── src/
        ├── App.jsx               # Main single-page app state, sessions, language, TTS control
        ├── index.css
        ├── main.jsx
        ├── services/
        │   └── api.js            # Axios client & typed API wrappers
        ├── utils/
        │   ├── i18n.js           # 218 UI translation keys x 4 languages
        │   └── speech.js         # Spoken summary builder, voice selection, transcript merging
        └── components/
            ├── ChatInput.jsx
            ├── ChatInterface.jsx
            ├── ChatMessage.jsx
            ├── DiseaseInfoPanel.jsx
            ├── DiseaseResults.jsx
            ├── DoctorRecommendation.jsx
            ├── FollowUpQuestions.jsx
            ├── HealthProfileModal.jsx
            ├── LanguageSelector.jsx
            ├── MedicineInfoPanel.jsx
            ├── ReportAnalysisCard.jsx
            ├── ReportUploader.jsx
            ├── SettingsModal.jsx
            ├── SeverityBadge.jsx
            ├── Sidebar.jsx
            ├── SymptomHistoryPanel.jsx
            ├── SymptomRelationships.jsx
            ├── SymptomTags.jsx
            ├── VoiceInput.jsx
            └── WelcomeScreen.jsx
```

*(Excluded from tree: `node_modules/`, `backend/venv/`, `.venv/`, `__pycache__/`, `frontend/dist/`, local `.env` files, and runtime SQLite `backend/healthmate.db`.)*

---

## 8. Installation and Setup (Windows)

### Prerequisites

- **Python 3.10+** (verified on Python `3.10.10`)
- **Node.js 18+ / npm** (verified on Node `v20.18.0` and npm `10.8.2`)
- **Google Gemini API Key** (optional—the application runs with full deterministic local fallback even without an API key)

### 1. Backend Setup (PowerShell)

Use `backend\venv` as the dedicated Python virtual environment so FastAPI, `google-genai`, `RapidOCR`, `pypdfium2`, and `opencv-python` stay consistent.

```powershell
# From the project root directory
cd backend

# Create the virtual environment (skip if backend\venv already exists)
python -m venv venv

# Activate the virtual environment
.\venv\Scripts\Activate.ps1

# Install all backend dependencies
pip install -r requirements.txt

# Copy the environment template and configure your values
Copy-Item .env.example .env
```

Edit `backend\.env` to add your `GEMINI_API_KEY` (see [Section 9](#9-environment-configuration)).

Start the FastAPI backend from the **project root** (recommended):

```powershell
cd ..
.\backend\venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

*(Alternatively, with `backend\venv` activated inside `backend\`, run `uvicorn main:app --host 127.0.0.1 --port 8000`.)*

Verify the backend is online at http://127.0.0.1:8000/api/health and interactive Swagger docs at http://127.0.0.1:8000/docs.

### 2. Frontend Setup (PowerShell)

Open a second PowerShell terminal from the project root:

```powershell
cd frontend

# Install Node dependencies
npm install

# Copy the frontend environment template (defaults to http://localhost:8000)
Copy-Item .env.example .env

# Start the Vite development server
npm run dev -- --host 127.0.0.1 --port 5173
```

Open http://127.0.0.1:5173 (or http://localhost:5173) in Chrome or Edge.

### 3. Production Frontend Build

```powershell
cd frontend
npm run build
```

This compiles the optimized production bundle into `frontend/dist/`.

---

## 9. Environment Configuration

> **Security Note:** Never commit `backend/.env` or `frontend/.env` to version control, and never expose `GEMINI_API_KEY` in frontend code or public repositories.

### Backend (`backend/.env`)

Based on `backend/.env.example`:

| Variable | Required | Example / Default | Description |
| :--- | :---: | :--- | :--- |
| `GEMINI_API_KEY` | Optional | `your_gemini_api_key_here` | Google Gemini API key loaded server-side only. Leave blank to run in local deterministic mode. |
| `GEMINI_MODEL` | Optional | `gemini-flash-lite-latest` | Preferred Gemini model name. |
| `GEMINI_TIMEOUT_SECONDS` | Optional | `15` | Per-request timeout in seconds (clamped between `3` and `45`). |
| `GEMINI_MAX_RETRIES` | Optional | `2` | Bounded retry attempts for transient `429`/`5xx`/timeout errors (clamped `0`–`3`). |
| `CORS_ORIGINS` | Optional | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated list of allowed browser origins. |
| `DATABASE_PATH` | Optional | `healthmate.db` | SQLite database file path (relative to `backend/` or absolute). |

### Frontend (`frontend/.env`)

Based on `frontend/.env.example`:

| Variable | Required | Example / Default | Description |
| :--- | :---: | :--- | :--- |
| `VITE_API_BASE_URL` | Optional | `http://localhost:8000` | Base URL for the FastAPI backend (can also be updated at runtime in the in-app **Settings** modal). |

---

## 10. API Documentation

Interactive Swagger UI is automatically served by FastAPI at:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### Endpoint Reference (`backend/main.py`)

| Method | Endpoint | Purpose | Request Details | Response Summary |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | Service metadata root | None | Service name, status, version, links to `/docs` and `/api/health`. |
| `GET` | `/health` | Basic health check | None | Service status, `ai_engine`, `gemini_configured`, `gemini_model`, timestamp. |
| `GET` | `/api/health` | Frontend health check alias | None | Same as `/health`. |
| `POST` | `/api/chat` | Run symptom analysis, follow-up, emergency check, or medicine/disease Q&A | JSON (`ChatRequest`): `message` (max 4000 chars), optional `session_id`, `language`, `profile_context`, `question_id`, `follow_up_field`, `follow_up_answer`. | `ChatResponse`: reply, `is_emergency`, symptoms, follow-ups, conditions, relationships, severity, doctor rec, medicine/disease card, profile notes, disclaimer. |
| `POST` | `/api/chat/update-symptoms` | Recalculate assessment from edited symptom tags | JSON (`SymptomUpdateRequest`): `session_id`, `symptoms[]`, optional `duration`, `severity_hint`, `language`, `profile_context`. | Updated `ChatResponse` persisted to session and history. |
| `GET` | `/api/sessions` | List saved chat sessions | None | `{ "sessions": [...] }` ordered by `updated_at DESC` with `message_count` and `language`. |
| `GET` | `/api/sessions/{session_id}/messages` | Fetch conversation messages and session language | Path: `session_id` | `{ "session_id", "language", "messages": [...] }`. |
| `PATCH` | `/api/sessions/{session_id}/language` | Synchronize active session language | Path: `session_id`; JSON (`SessionLanguageUpdate`): `{ "language": "en\|kn\|hi\|hinglish" }` (max 32 chars). | `{ "updated": bool, "session_id", "language" }`. |
| `DELETE` | `/api/sessions/{session_id}` | Delete a single session and its messages | Path: `session_id` | `{ "deleted": bool, "session_id" }`. |
| `DELETE` | `/api/sessions` | Delete all chat sessions and messages | None | `{ "cleared": true }`. |
| `GET` | `/api/symptoms/catalog` | Fetch localized 24-symptom catalog | Query: `lang` (`en`, `kn`, `hi`, `hinglish`). | `{ "symptoms": [{ "id", "label", "category" }] }`. |
| `POST` | `/api/reports/analyze` | Parse medical report (PDF/JPG/PNG), evaluate lab ranges, save report & chat entry | Multipart form: `file` (PDF/JPG/JPEG/PNG, max 10 MB), optional `manual_text`, `session_id`, `language`. | `ReportAnalysisOut`: `tests[]`, `abnormal_values[]`, `extracted_summary`, `ai_explanation`, `key_findings[]`, `extraction_notes`, `pages_processed`, `disclaimer`, `session_id`. |
| `GET` | `/api/reports` | List saved medical report analyses | None | `{ "reports": [...] }` ordered by `created_at DESC`. |
| `DELETE` | `/api/reports/{report_id}` | Delete a single saved report | Path: `report_id` | `{ "deleted": bool, "id" }`. |
| `DELETE` | `/api/reports` | Clear all saved medical reports | None | `{ "cleared": true }`. |
| `GET` | `/api/medicines` | Search or list localized medicine info | Query: optional `q`, `lang`. | `{ "medicines": [...], "total": int }`. |
| `GET` | `/api/diseases` | Search or list localized disease hub entries | Query: optional `q`, `lang`. | `{ "diseases": [...], "total": int }`. |
| `GET` | `/api/profile` | Retrieve stored personal health profile | None | `HealthProfileOut` (returns empty default with `consent_given: false` if unset). |
| `PUT` | `/api/profile` | Create or update personal health profile | JSON (`HealthProfileIn`): requires `consent_given: true` (returns HTTP `400` otherwise). | Saved `HealthProfileOut` with `updated_at`. |
| `DELETE` | `/api/profile` | Delete personal health profile | None | `{ "deleted": true }`. |
| `GET` | `/api/history` | List saved symptom assessments | None | `{ "history": [...] }` ordered by `timestamp DESC`. |
| `DELETE` | `/api/history/{record_id}` | Delete a single symptom history entry | Path: `record_id` | `{ "deleted": bool, "id" }`. |
| `DELETE` | `/api/history` | Clear all symptom history entries | None | `{ "cleared": true }`. |

---

## 11. Database

AI HealthMate uses **SQLite** (`backend/healthmate.db`), initialized automatically on FastAPI startup via `init_db()` in `backend/database.py`. Every connection enables `PRAGMA foreign_keys = ON;`, uses parameterized `?` queries, and closes inside `try/finally` blocks.

### Tables and Relationships

| Table | Primary Key | Relationships / Constraints | Purpose |
| :--- | :--- | :--- | :--- |
| `chat_sessions` | `id` (`TEXT`) | Referenced by `chat_messages.session_id` | Stores chat threads, titles, normalized `language`, serialized conversation `state_json`, and timestamps. |
| `chat_messages` | `id` (`TEXT`) | `FOREIGN KEY (session_id) REFERENCES chat_sessions(id) ON DELETE CASCADE` | Stores ordered `user` and `assistant` messages along with structured `payload_json` (conditions, severity, reports, etc.) so historical messages retain their original language and cards. |
| `health_profile` | `id` (`INTEGER`) | `CHECK (id = 1)` (single local profile) | Stores explicit `consent_given` flag, `data_json` (age, gender, conditions, allergies, medications, history), and `updated_at`. |
| `symptom_history` | `id` (`TEXT`) | Optional `session_id` link (retained independently if a chat is deleted) | Stores timestamped symptom assessments (`symptoms_json`, `duration`, `severity`, `conditions_json`, `recommendation_json`, `summary`). |
| `medical_reports` | `id` (`TEXT`) | Standalone report archive | Stores uploaded report metadata (`filename`, `file_type`), full `analysis_json`, and `created_at`. |

---

## 12. Medical Report OCR Pipeline

Implemented in `backend/report_parser.py` and `backend/main.py`:

1. **Upload Validation & Sanitization:**
   - Enforces extension allowlist (`pdf`, `jpg`, `jpeg`, `png`), 10 MB maximum file size, non-empty payload check, and binary magic-byte verification (`%PDF-`, JPEG `\xff\xd8\xff`, PNG `\x89PNG\r\n\x1a\n`).
   - Sanitizes filenames by stripping directory traversal (`/` and `\`), removing ASCII control characters, and capping length at 150 characters while preserving the extension. Files are processed strictly in memory without leaving temp files on disk.
2. **Multi-Format Extraction:**
   - **JPG / JPEG / PNG:** Validated via Pillow, checked for sharpness via OpenCV Laplacian variance (`_check_image_blur` warns on blurry images), upscaled gently if narrow, and processed using **RapidOCR** (`rapidocr-onnxruntime`, with optional Tesseract support if installed).
   - **Text-Based PDFs:** Extracted directly via `pypdf`.
   - **Scanned & Multi-Page PDFs (up to 12 pages):** Each page is checked for an embedded text layer; image-only pages are rendered with `pypdfium2` and passed through RapidOCR, supporting hybrid text + scanned multi-page documents.
   - **Optional Manual Notes:** Users can supplement blurry scans with manually typed lab values in the uploader drawer.
3. **Laboratory Value Extraction (27 Markers):**
   - Recognizes CBC (`Hemoglobin`, `WBC`, `RBC`, `Platelets`), Metabolic/Diabetes (`Fasting Glucose`, `Random/Post-Prandial Glucose`, `HbA1c`), Lipid Profile (`Total Cholesterol`, `LDL`, `HDL`, `Triglycerides`), Thyroid (`TSH`), Vitamins & Inflammation (`Vitamin D`, `Vitamin B12`, `CRP`), Liver Function Tests (`ALT/SGPT`, `AST/SGOT`, `Total Bilirubin`, `ALP`, `Albumin`), and Kidney/Electrolyte Tests (`Creatinine`, `BUN`, `Urea`, `Uric Acid`, `eGFR`, `Sodium`, `Potassium`).
   - Preserves exact numeric values and scientific units, uses printed report reference ranges when detected (or standard adult clinical ranges otherwise), classifies markers as `Normal`, `High`, `Low`, `Borderline`, or `Unavailable`, and never invents missing values.
4. **AI Plain-Language Explanation & Fallback:**
   - Sends **only** anonymized extracted marker rows to `generate_report_explanation()` in the selected language (no patient name, phone number, address, or raw document text). If Gemini is unavailable, deterministic localized summaries and per-test explanations still display cleanly.

---

## 13. Multilingual and Voice Support

### Multilingual Support (`en`, `kn`, `hi`, `hinglish`)

- **UI Localization:** `frontend/src/utils/i18n.js` maintains **218 keys** with 100% parity across English, Kannada (`ಕನ್ನಡ`), Hindi (`हिन्दी`), and Hinglish.
- **Backend Localization:** `backend/i18n_backend.py` localizes symptoms, conditions, symptom relationships, severity guidance, emergency warnings, doctor recommendations, profile notes, 14 medicines (preserving generic/brand names), 12 diseases, and report summaries/disclaimers (preserving exact lab numbers and units).
- **Persistence:** Selected language is stored in `localStorage` (`healthmate_lang`) and synced with the active session via `PATCH /api/sessions/{session_id}/language`. Previous chat messages remain verbatim in the language they were created in.

### Voice-Based Interaction

- **Speech-to-Text (`VoiceInput.jsx`, `ChatInput.jsx`):** Uses the browser Web Speech API (`SpeechRecognition` / `webkitSpeechRecognition`) with microphone permission checks, start/stop controls, live interim transcription preview, append-only insertion into existing typed text, and result-index deduplication to avoid repeated phrases. Gracefully displays dismissible notices on mic denial or unsupported browsers while keeping text chat active.
- **Text-to-Speech (`frontend/src/utils/speech.js`, `App.jsx`):** Builds a concise natural spoken summary (conversational reply, severity, emergency steps, top conditions, and doctor recommendation—never raw JSON). Prevents overlapping audio via cancellation + monotonic session tracking, provides per-message **Listen / Stop** controls and a floating **Stop speaking** button, and persists the **Auto-speak** toggle in `localStorage` (`healthmate_auto_speak`).
- **Multilingual Voice Honesty:** Selects matching browser voices (`en-*`, `kn-IN`, `hi-IN`, `en-IN`). If a Kannada or Hindi voice is not installed in the user's browser/OS, AI HealthMate displays a friendly amber notice instead of silently failing or falsely claiming native voice support, allowing text chat to continue normally.

---

## 14. AI and Safety Mechanisms

- **Deterministic Emergency Override:** `detect_emergency()` checks multilingual red-flag phrases (e.g., severe chest pain, inability to breathe, fainting, vomiting blood) and high-risk symptom combinations before any LLM call. When triggered, `analyzer.py` returns an immediate emergency response (`108 / 112 / 911`, nearest ER) and **never calls Gemini**.
- **Grounded Gemini Integration:** For non-emergency turns, `backend/gemini_service.py` passes deterministic severity, conditions, and doctor routing into a safety-constrained system instruction that forbids confirmed diagnoses, percentage confidence scores, prescriptions, and downplaying urgency.
- **Resilience & Fallback:** Enforces strict timeouts (`15s` default), bounded exponential retries on transient `429`/`5xx` errors, API-key redaction in error logs, and automatic fallback to the local clinical engine if Gemini fails or no API key is configured.
- **Privacy Protections:** Health profile storage requires explicit user consent (`consent_given: true`), `GEMINI_API_KEY` stays strictly on the backend, and medical report prompts sent to Gemini strip all personal identifiers and raw document text.
- **Medical Disclaimers:** Non-diagnostic and non-prescriptive educational disclaimers are shown on symptom assessments, medicine cards, and medical report cards in all four languages.

---

## 15. Testing and Verification

### Automated & Live API Verification Results (Executed)

| Verification Suite | Result | Details |
| :--- | :---: | :--- |
| **Full Backend & API Regression Suite** | **55 / 55 PASSED** | Tested all REST endpoints, 13 feature workflows, follow-up `"None of these"` & `"Yes"` flows, 12 OCR/upload cases (JPG, JPEG, PNG, text PDF, 1-page scanned PDF, 2-page scanned PDF, blurry image, corrupted PDF/PNG, unsupported `.txt`, spoofed magic bytes, path traversal), Gemini live connection, invalid key/model fallback, 503 timeout retry, emergency Gemini-bypass across all 4 languages, report PII-exclusion check, CORS, SQLi probes, and `26/26` Vite modules (`200 OK`). |
| **Targeted Audit Hardening Suite** | **6 / 6 PASSED** | Verified `normalize_lang()` in chat/update endpoints, `ChatRequest.message` `max_length=4000` (`422`), `SessionLanguageUpdate` validation (`422`/`200`), control-character & 150-char filename sanitization, SQLite `try/finally` connection cleanup across 11 DB helpers on exception, and `OpenCV 5.1.0` + `RapidOCR` availability in `backend/venv`. |
| **Voice Logic Unit Tests** | **7 / 7 PASSED** | Verified typed-text + transcript append, duplicate prevention, live interim + final recognition event handling, honest Kannada/Hindi voice unavailability detection, concise normal & emergency spoken summaries, `localStorage` auto-speak persistence, and non-overlapping speech cancellation. |
| **Multilingual Key Parity (`i18n.js`)** | **218 / 218 PASSED** | `0` missing, `0` extra, and `0` empty keys across `en`, `kn`, `hi`, and `hinglish`. |
| **Backend Compilation (`py_compile`)** | **PASS** | All 8 backend Python modules compiled with exit code `0`. |
| **Frontend Production Build (`npm run build`)** | **PASS** | Vite compiled `1,658` modules into `frontend/dist/` cleanly with zero errors. |
| **SQLite Database Integrity Checks** | **PASS** | `PRAGMA integrity_check = ok`, `PRAGMA foreign_key_check = 0` violations; original database row counts preserved unchanged after test cleanup. |

### Manual Browser / Hardware Verification (Not Automated)

Because automated CLI test runners do not have attached physical audio hardware or a live interactive browser session, the following checks should be verified manually in Chrome or Edge at http://127.0.0.1:5173:

- Live physical microphone permission prompt and spoken speech-to-text capture.
- Physical speaker playback and OS-installed Kannada/Hindi voice availability on the target machine.
- Live browser DevTools console cleanliness and physical mobile-device viewport inspection.
- Real-world smartphone camera photo of a printed lab report.

---

## 16. Limitations

- **Not a medical diagnostic tool:** Possible conditions, severity levels, and report summaries are informational guidance based on structured rules and LLM phrasing—not confirmed diagnoses or prescriptions.
- **Browser and OS voice dependency:** Speech recognition and text-to-speech depend on browser Web Speech API support (best in Chromium-based browsers) and locally installed OS language voices.
- **External API dependency for Gemini phrasing:** While deterministic fallback keeps the app operational offline or during quota/network outages, richer conversational phrasing and AI report explanations require internet access and a valid `GEMINI_API_KEY`.
- **OCR image quality sensitivity:** Heavily blurred, low-contrast, skewed, or handwritten medical reports reduce OCR accuracy; the optional manual lab-value notes input is provided as a fallback.
- **Single-user local prototype:** Uses a single local SQLite profile (`id = 1`) without multi-user authentication or cloud sync.

---

## 17. Future Enhancements

- Add additional Indian regional languages (e.g., Tamil, Telugu, Marathi, Malayalam) with localized clinical catalogs.
- Expand the clinical symptom lexicon, condition reasoning database, and supported laboratory marker panels (e.g., full iron studies, arterial blood gases, cardiac markers).
- Integrate verified doctor directory search or teleconsultation booking links.
- Improve accessibility (WCAG keyboard navigation, ARIA live announcements, high-contrast theme option).
- Add user authentication, encrypted database storage, containerization (Docker), and cloud deployment configuration for production scalability.

---

## 18. Disclaimer

> **Medical Disclaimer:** AI HealthMate is an **educational and prototype healthcare assistance application**. It does **not** provide medical diagnoses, clinical advice, prescriptions, or dosage recommendations, and it is **not** a substitute for a qualified physician, pharmacist, or licensed healthcare provider.
>
> **Emergencies:** If you or someone nearby experiences a medical emergency (such as severe chest pain, difficulty breathing, sudden weakness/slurred speech, uncontrolled bleeding, or loss of consciousness), **stop using this application and call local emergency services (108 / 112 / 911) or go to the nearest hospital Emergency Department immediately.**

---

## 19. Contributors and Acknowledgements

### Contributors

*(Add project team member details below.)*

- **[Your Name]** — Full-Stack Development & AI Integration (`[GitHub / LinkedIn URL]`)
- **[Team Member Name]** — *[Role]* (`[GitHub / LinkedIn URL]`)

### Acknowledgements

- [FastAPI](https://fastapi.tiangolo.com/) and [Pydantic](https://docs.pydantic.dev/) for the backend REST framework.
- [React](https://react.dev/), [Vite](https://vite.dev/), [Tailwind CSS](https://tailwindcss.com/), and [Lucide](https://lucide.dev/) for the single-page chat interface.
- [Google GenAI SDK (`google-genai`)](https://ai.google.dev/) for Gemini conversational support.
- [RapidOCR](https://github.com/RapidAI/RapidOCR), [pypdf](https://pypdf.readthedocs.io/), [pypdfium2](https://github.com/pypdfium2-team/pypdfium2), and [OpenCV](https://opencv.org/) for local PDF and image report processing.
