-- ============================================================================
-- AI HealthMate – Optional Fictional Demonstration Seed Data
-- ============================================================================
-- IMPORTANT:
--   - All records below are 100% FICTIONAL / SYNTHETIC demonstration data.
--   - Do NOT run this file in a production database containing real user data.
--   - Safe to re-run (uses ON CONFLICT DO NOTHING).
--   - Run AFTER executing supabase/schema.sql in Supabase SQL Editor.
-- ============================================================================

BEGIN;

-- 1. Fictional Chat Session (English symptom check)
INSERT INTO public.chat_sessions (id, title, language, state_json, created_at, updated_at)
VALUES (
    '11111111-1111-4111-8111-111111111111',
    'Headache & Fever',
    'en',
    '{
        "symptoms": ["headache", "fever"],
        "duration": "1–3 days",
        "severity_hint": "Moderate",
        "turn_count": 1,
        "asked_fields": ["pattern"],
        "answered_details": {},
        "history_record_id": "44444444-4444-4444-8444-444444444444"
    }'::jsonb,
    '2026-01-15T09:00:00Z',
    '2026-01-15T09:00:05Z'
)
ON CONFLICT (id) DO NOTHING;

-- 2. Fictional Chat Messages for the session above
INSERT INTO public.chat_messages (id, session_id, role, content, payload_json, created_at)
VALUES
(
    '22222222-2222-4222-8222-222222222221',
    '11111111-1111-4111-8111-111111111111',
    'user',
    'I have had a moderate headache and fever for 2 days.',
    NULL,
    '2026-01-15T09:00:00Z'
),
(
    '22222222-2222-4222-8222-222222222222',
    '11111111-1111-4111-8111-111111111111',
    'assistant',
    'Having a headache and fever for two days can be uncomfortable. Rest, stay hydrated, and monitor for any worsening symptoms. Please review the structured guidance below and consult a physician if symptoms persist.',
    '{
        "is_emergency": false,
        "extracted_symptoms": [
            {"id": "headache", "label": "Headache", "category": "Neurological", "severity": "Moderate", "duration": "1–3 days"},
            {"id": "fever", "label": "Fever", "category": "Systemic", "severity": "Moderate", "duration": "1–3 days"}
        ],
        "duration": "1–3 days",
        "reported_severity": "Moderate",
        "possible_conditions": [
            {
                "name": "Influenza (Seasonal Flu)",
                "likelihood": "Higher possibility",
                "reasoning": "Fever paired with headache commonly accompanies seasonal viral illnesses.",
                "associated_symptoms": ["Body Aches", "Fatigue", "Dry Cough"],
                "matched_symptoms": ["Headache", "Fever"]
            }
        ],
        "severity_assessment": {
            "level": "Moderate",
            "color": "yellow",
            "explanation": "Your symptom combination warrants attentive monitoring and a timely outpatient consultation if symptoms persist.",
            "immediate_actions": [
                "Schedule a medical review within 24–48 hours if symptoms do not improve.",
                "Stay hydrated and rest well."
            ]
        },
        "doctor_recommendation": {
            "recommended": true,
            "specialty": "General Physician",
            "urgency": "Soon (within 24–48 hours)",
            "reason": "A General Physician provides a comprehensive initial evaluation.",
            "emergency_override": false
        },
        "disclaimer": "Informational guidance only — not a substitute for professional medical diagnosis."
    }'::jsonb,
    '2026-01-15T09:00:05Z'
)
ON CONFLICT (id) DO NOTHING;

-- 3. Fictional Personal Health Profile (singleton id = 1, explicit consent)
INSERT INTO public.health_profile (id, consent_given, data_json, updated_at)
VALUES (
    1,
    TRUE,
    '{
        "name": "Demo User",
        "age": "32",
        "gender": "Prefer not to say",
        "existing_conditions": ["Seasonal Allergic Rhinitis"],
        "allergies": ["Dust"],
        "current_medications": [],
        "medical_history": "Fictional demonstration profile only."
    }'::jsonb,
    '2026-01-15T08:55:00Z'
)
ON CONFLICT (id) DO NOTHING;

-- 4. Fictional Symptom History Record linked to the session above
INSERT INTO public.symptom_history (
    id, session_id, timestamp, symptoms_json, duration, severity,
    severity_color, conditions_json, recommendation_json, summary
)
VALUES (
    '44444444-4444-4444-8444-444444444444',
    '11111111-1111-4111-8111-111111111111',
    '2026-01-15T09:00:05Z',
    '["Headache", "Fever"]'::jsonb,
    '1–3 days',
    'Moderate',
    'yellow',
    '[{"name": "Influenza (Seasonal Flu)", "likelihood": "Higher possibility"}]'::jsonb,
    '{"recommended": true, "specialty": "General Physician", "urgency": "Soon (within 24–48 hours)"}'::jsonb,
    'Headache and fever assessment for 2 days (fictional demo record).'
)
ON CONFLICT (id) DO NOTHING;

-- 5. Fictional Medical Report Metadata Record
INSERT INTO public.medical_reports (id, filename, file_type, analysis_json, created_at)
VALUES (
    '55555555-5555-4555-8555-555555555555',
    'demo_cbc_sample.pdf',
    'PDF',
    '{
        "id": "55555555-5555-4555-8555-555555555555",
        "filename": "demo_cbc_sample.pdf",
        "file_type": "PDF",
        "pages_processed": 1,
        "extracted_summary": "Analyzed demo_cbc_sample.pdf (PDF, 1p). Identified 2 laboratory marker(s), including 1 flagged outside reference range.",
        "tests": [
            {
                "name": "Hemoglobin (Hb)",
                "observed_value": "10.8",
                "unit": "g/dL",
                "reference_range": "12.0 – 17.5 g/dL",
                "status": "Low",
                "explanation": "Below typical adult reference range; please review with your doctor."
            },
            {
                "name": "Serum Creatinine",
                "observed_value": "0.9",
                "unit": "mg/dL",
                "reference_range": "0.6 – 1.3 mg/dL",
                "status": "Normal",
                "explanation": "Within normal adult kidney-filtration range."
            }
        ],
        "abnormal_values": [
            {
                "name": "Hemoglobin (Hb)",
                "observed_value": "10.8",
                "unit": "g/dL",
                "reference_range": "12.0 – 17.5 g/dL",
                "status": "Low",
                "explanation": "Below typical adult reference range; please review with your doctor."
            }
        ],
        "key_findings": [
            "1 value(s) outside reference range: Hemoglobin (Hb) (Low).",
            "Total recognized lab parameters parsed: 2."
        ],
        "disclaimer": "This automated report summary is for educational understanding only and does NOT replace a licensed doctor''s or pathologist''s clinical evaluation."
    }'::jsonb,
    '2026-01-15T09:10:00Z'
)
ON CONFLICT (id) DO NOTHING;

COMMIT;
