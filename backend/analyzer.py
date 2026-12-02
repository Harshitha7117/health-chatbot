import re
from typing import Any, Dict, List, Optional, Tuple

try:
    from .knowledge_base import (
        SYMPTOM_CATALOG,
        SYMPTOM_BY_ID,
        EMERGENCY_PHRASES,
        EMERGENCY_COMBINATIONS,
        SYMPTOM_RELATIONSHIPS,
        CONDITIONS_CATALOG,
        FOLLOW_UP_BANK,
        MEDICINE_DATABASE,
        DISEASE_DATABASE,
        LOCALIZED_COPY,
    )
except ImportError:
    from knowledge_base import (
        SYMPTOM_CATALOG,
        SYMPTOM_BY_ID,
        EMERGENCY_PHRASES,
        EMERGENCY_COMBINATIONS,
        SYMPTOM_RELATIONSHIPS,
        CONDITIONS_CATALOG,
        FOLLOW_UP_BANK,
        MEDICINE_DATABASE,
        DISEASE_DATABASE,
        LOCALIZED_COPY,
    )

try:
    from .gemini_service import generate_general_health_reply, generate_symptom_reply
    from .i18n_backend import (
        DISEASE_TRANSLATIONS,
        PROFILE_NOTE_TEMPLATES,
        RELATIONSHIP_PAIR_MEANINGS,
        RELATIONSHIP_TEMPLATES,
        get_severity_copy,
        get_symptom_label,
        localize_condition,
        localize_disease,
        localize_doctor_rec,
        localize_duration,
        localize_intensity,
        localize_medicine,
    )
except ImportError:
    from gemini_service import generate_general_health_reply, generate_symptom_reply
    from i18n_backend import (
        DISEASE_TRANSLATIONS,
        PROFILE_NOTE_TEMPLATES,
        RELATIONSHIP_PAIR_MEANINGS,
        RELATIONSHIP_TEMPLATES,
        get_severity_copy,
        get_symptom_label,
        localize_condition,
        localize_disease,
        localize_doctor_rec,
        localize_duration,
        localize_intensity,
        localize_medicine,
    )


def _get_lang(language: Optional[str]) -> str:
    return language if language in LOCALIZED_COPY else "en"


def extract_duration(text: str) -> Optional[str]:
    lowered = text.lower()
    patterns = [
        (r"(started today|since today|today|few hours|aaj|ಇಂದು|आज)", "Started today / < 24 hours"),
        (r"(1[\s\-–to]+3\s*days|two days|2 days|3 days|yesterday|kal se|1–3 din|1–3 ದಿನ|1–3 दिन)", "1–3 days"),
        (r"(4[\s\-–to]+7\s*days|5 days|6 days|a week|4–7 din|4–7 ದಿನ|4–7 दिन)", "4–7 days"),
        (r"(more than a week|2 weeks|weeks|month|months|1 hafte se zyada|ಒಂದು ವಾರಕ್ಕಿಂತ ಹೆಚ್ಚು|एक हफ्ते से ज्यादा)", "More than a week"),
        (r"(\d+)\s*(hours?|hrs?|days?|weeks?|months?)", None),
    ]
    for pat, label in patterns:
        m = re.search(pat, lowered)
        if m:
            if label:
                return label
            return f"{m.group(1)} {m.group(2)}"
    return None


def extract_severity_hint(text: str) -> Optional[str]:
    lowered = text.lower()
    if re.search(r"\b(severe|intense|unbearable|worst|extreme|hard to tolerate|bahut zyada|tez|ತೀವ್ರ|गंभीर)\b", lowered):
        return "Severe"
    if re.search(r"\b(moderate|medium|affecting daily|routine affect|ಮಧ್ಯಮ|मध्यम)\b", lowered):
        return "Moderate"
    if re.search(r"\b(mild|slight|little|manageable|light|halka|ಸೌಮ್ಯ|हल्के)\b", lowered):
        return "Mild"
    return None


def extract_symptoms(text: str) -> List[str]:
    lowered = text.lower()
    found: List[str] = []
    # Respect simple negation like "no fever", "without nausea", "not having cough"
    for symptom in SYMPTOM_CATALOG:
        for syn in symptom["synonyms"]:
            syn_low = syn.lower()
            idx = -1
            if syn_low.isascii():
                match = re.search(rf"(?<![a-z0-9]){re.escape(syn_low)}(?![a-z0-9])", lowered)
                if match:
                    idx = match.start()
            else:
                idx = lowered.find(syn_low)

            if idx != -1:
                prefix = lowered[max(0, idx - 18) : idx]
                if re.search(r"\b(no|not|without|nahi|none|illa|ಇಲ್ಲ|नहीं)\s*$", prefix.strip()):
                    continue
                if symptom["id"] not in found:
                    found.append(symptom["id"])
                break
    return found


def detect_emergency(text: str, symptom_ids: List[str], severity_hint: Optional[str]) -> Tuple[bool, str]:
    lowered = text.lower()
    for phrase in EMERGENCY_PHRASES:
        if phrase.lower() in lowered:
            return True, f"Detected urgent warning sign ('{phrase}')."

    sym_set = set(symptom_ids)
    for combo in EMERGENCY_COMBINATIONS:
        if combo.issubset(sym_set):
            labels = " + ".join(SYMPTOM_BY_ID[s]["label"] for s in combo if s in SYMPTOM_BY_ID)
            return True, f"High-risk symptom combination detected ({labels})."

    if severity_hint == "Severe" and ("chest_pain" in sym_set or "shortness_of_breath" in sym_set):
        return True, "Severe chest or breathing symptom reported."

    return False, ""


def detect_medicine_query(text: str) -> Optional[Dict[str, Any]]:
    lowered = text.lower()
    # Direct match on medicine name or generic name
    for med in MEDICINE_DATABASE:
        tokens = [med["id"], med["generic_name"].lower()]
        # Also pull brand names inside parentheses
        for part in re.findall(r"[a-zA-Z0-9]+", med["name"].lower()):
            if len(part) >= 4:
                tokens.append(part)
        for tok in set(tokens):
            if tok in {"tablet", "inhaler", "salts", "oral", "acid", "sodium", "vitamin"}:
                continue
            if re.search(rf"\b{re.escape(tok)}\b", lowered):
                return med
    return None


def detect_disease_query(text: str) -> Optional[Dict[str, Any]]:
    lowered = text.lower()
    info_intent = any(
        k in lowered
        for k in [
            "what is", "tell me about", "info about", "information on", "explain",
            "disease", "condition", "causes of", "prevention of", "symptoms of",
            "के बारे में", "क्या है", "क्या होता है", "जानकारी", "लक्षण बताएं",
            "ಕಾಯಿಲೆ", "ಬಗ್ಗೆ ತಿಳಿಸಿ", "ಬಗ್ಗೆ ಮಾಹಿತಿ", "ಎಂದರೇನು",
            "ke baare mein", "ke baare me", "kya hota hai", "kya hai", "batao",
        ]
    )
    if not info_intent:
        return None
    for dis in DISEASE_DATABASE:
        candidates = {
            dis["id"].replace("_", " "),
            dis["name"].lower().split("(")[0].strip(),
            dis["name"].lower(),
        }
        for lang_tr in DISEASE_TRANSLATIONS.get(dis["id"], {}).values():
            loc_name = (lang_tr.get("name") or "").lower().strip()
            if loc_name:
                candidates.add(loc_name)
                candidates.add(loc_name.split("(")[0].strip())
        if any(c and c in lowered for c in candidates):
            return dis
    return None


def is_greeting(text: str) -> bool:
    cleaned = re.sub(r"[^a-zA-Z\u0900-\u097F\u0C80-\u0CFF\s]", "", text).strip().lower()
    greetings = {
        "hi", "hello", "hey", "good morning", "good afternoon", "good evening",
        "namaste", "namaskara", "ನಮಸ್ಕಾರ", "नमस्ते", "hello healthmate", "hi healthmate"
    }
    return cleaned in greetings


def build_symptom_relationships(symptom_ids: List[str], language: str = "en") -> Optional[Dict[str, Any]]:
    if not symptom_ids:
        return None

    lang = _get_lang(language)
    sym_set = set(symptom_ids)
    clusters = []
    commonly_associated: List[str] = []

    def sym_label(sid: str) -> str:
        fallback = SYMPTOM_BY_ID[sid]["label"] if sid in SYMPTOM_BY_ID else sid.replace("_", " ").title()
        return get_symptom_label(sid, fallback, lang)

    for rel in SYMPTOM_RELATIONSHIPS:
        pair = rel["pair"]
        if pair.issubset(sym_set):
            pair_ids = [s for s in pair if s in SYMPTOM_BY_ID]
            pair_labels = [sym_label(s) for s in pair_ids]
            meaning = RELATIONSHIP_PAIR_MEANINGS.get(frozenset(pair), {}).get(lang, rel["meaning"])
            clusters.append(
                {
                    "primary": pair_labels[0],
                    "connected": pair_labels[1:],
                    "clinical_meaning": meaning,
                }
            )
            for wf in rel["watch_for"]:
                # Map watch_for label to localized symptom if it exists in catalog
                wf_loc = wf
                for cat_item in SYMPTOM_CATALOG:
                    if cat_item["label"].lower() == wf.lower():
                        wf_loc = get_symptom_label(cat_item["id"], wf, lang)
                        break
                if wf_loc not in commonly_associated and all(wf_loc.lower() != sym_label(s).lower() for s in sym_set if s in SYMPTOM_BY_ID):
                    commonly_associated.append(wf_loc)

    # If single symptom or no explicit pair matched, suggest commonly associated symptoms from matching conditions
    if not clusters:
        primary_label = sym_label(symptom_ids[0])
        related_labels = [sym_label(s) for s in symptom_ids[1:] if s in SYMPTOM_BY_ID]
        for cond in CONDITIONS_CATALOG:
            if any(s in cond["symptoms"] for s in sym_set):
                loc_cond = localize_condition(
                    cond["id"],
                    {"name": cond["name"], "likelihood": "Moderate", "reasoning": cond["reasoning"], "associated_symptoms": cond["associated"]},
                    [],
                    lang,
                )
                for assoc in loc_cond["associated_symptoms"]:
                    if assoc not in commonly_associated and assoc.lower() != primary_label.lower():
                        commonly_associated.append(assoc)
                        if len(commonly_associated) >= 5:
                            break
            if len(commonly_associated) >= 5:
                break

        clusters.append(
            {
                "primary": primary_label,
                "connected": related_labels if related_labels else commonly_associated[:2],
                "clinical_meaning": RELATIONSHIP_TEMPLATES["fallback_meaning"][lang].format(primary=primary_label),
            }
        )

    if len(symptom_ids) > 1:
        names = ", ".join(sym_label(s) for s in symptom_ids)
        summary = RELATIONSHIP_TEMPLATES["multi_summary"][lang].format(names=names)
        impact = RELATIONSHIP_TEMPLATES["multi_impact"][lang]
    else:
        name = sym_label(symptom_ids[0])
        summary = RELATIONSHIP_TEMPLATES["single_summary"][lang].format(name=name)
        impact = RELATIONSHIP_TEMPLATES["single_impact"][lang]

    return {
        "summary": summary,
        "clusters": clusters[:3],
        "commonly_associated": commonly_associated[:5],
        "combination_impact": impact,
    }


def predict_conditions(symptom_ids: List[str], language: str = "en") -> List[Dict[str, Any]]:
    if not symptom_ids:
        return []

    lang = _get_lang(language)
    sym_set = set(symptom_ids)
    scored = []
    for cond in CONDITIONS_CATALOG:
        weights = cond["symptoms"]
        matched = [s for s in sym_set if s in weights]
        if not matched:
            continue
        score = sum(weights[s] for s in matched)
        max_possible = sum(sorted(weights.values(), reverse=True)[: max(len(sym_set), 2)])
        ratio = score / max(max_possible, 1)
        scored.append((score, ratio, len(matched), cond, matched))

    scored.sort(key=lambda x: (x[0], x[2], x[1]), reverse=True)
    results = []
    for idx, (score, ratio, match_cnt, cond, matched) in enumerate(scored[:4]):
        # Qualitative likelihood categories ONLY (never fake % confidence scores)
        if idx == 0 and (score >= 4 or (match_cnt >= 2 and ratio >= 0.55)):
            likelihood = "Higher possibility"
        elif score >= 3 or match_cnt >= 2:
            likelihood = "Moderate"
        else:
            likelihood = "Low"

        localized = localize_condition(
            cond["id"],
            {
                "name": cond["name"],
                "likelihood": likelihood,
                "reasoning": cond["reasoning"],
                "associated_symptoms": cond["associated"],
            },
            matched,
            lang,
        )
        localized["_specialty"] = cond["specialty"]
        localized["_base_severity"] = cond["base_severity"]
        results.append(localized)
    return results


def assess_severity(
    symptom_ids: List[str],
    duration: Optional[str],
    severity_hint: Optional[str],
    conditions: List[Dict[str, Any]],
    is_emergency: bool,
    emergency_reason: str,
    profile_context: Optional[Dict[str, Any]],
    language: str = "en",
) -> Dict[str, Any]:
    lang = _get_lang(language)
    if is_emergency:
        em_copy = get_severity_copy("Emergency", lang, emergency_reason)
        return {
            "level": "Emergency",
            "color": "red",
            "explanation": em_copy["explanation"],
            "immediate_actions": em_copy["immediate_actions"],
        }

    sym_set = set(symptom_ids)
    level = "Low"

    # Base escalation from symptoms & conditions
    high_risk_symptoms = {"chest_pain", "shortness_of_breath", "stiff_neck", "palpitations"}
    moderate_symptoms = {"fever", "vomiting", "diarrhea", "dizziness", "burning_urination", "body_ache"}

    if sym_set & high_risk_symptoms:
        level = "High"
    elif severity_hint == "Severe":
        level = "High"
    elif len(sym_set) >= 3 or (sym_set & moderate_symptoms) or severity_hint == "Moderate":
        level = "Moderate"

    if duration and ("More than a week" in duration or "4–7 days" in duration) and level == "Low":
        level = "Moderate"

    # Elevate if top condition baseline is High
    if conditions and conditions[0].get("_base_severity") == "High" and level in {"Low", "Moderate"}:
        level = "High"

    # Consider higher-risk health profile context (e.g., age >= 65 or chronic conditions)
    if profile_context and profile_context.get("consent_given"):
        age_str = str(profile_context.get("age") or "").strip()
        if age_str.isdigit() and int(age_str) >= 65 and level == "Low" and ("fever" in sym_set or "dizziness" in sym_set):
            level = "Moderate"

    color_map = {"Low": "green", "Moderate": "yellow", "High": "orange"}
    sev_copy = get_severity_copy(level, lang)
    return {
        "level": level,
        "color": color_map[level],
        "explanation": sev_copy["explanation"],
        "immediate_actions": sev_copy["immediate_actions"],
    }


def recommend_doctor(
    symptom_ids: List[str],
    conditions: List[Dict[str, Any]],
    severity: Dict[str, Any],
    is_emergency: bool,
    language: str = "en",
) -> Dict[str, Any]:
    lang = _get_lang(language)
    if is_emergency:
        loc = localize_doctor_rec("Emergency Medicine / Nearest ER", "Emergency", True, lang)
        return {
            "recommended": True,
            "specialty": loc["specialty"],
            "urgency": loc["urgency"],
            "reason": loc["reason"],
            "emergency_override": True,
        }

    sym_set = set(symptom_ids)
    # Specialty mapping priority
    if "chest_pain" in sym_set or "palpitations" in sym_set:
        specialty = "Cardiologist"
    elif "skin_rash" in sym_set and len(sym_set) <= 2 and "fever" not in sym_set:
        specialty = "Dermatologist"
    elif "pelvic_pain" in sym_set:
        specialty = "Gynecologist"
    elif "stomach_pain" in sym_set or "acidity" in sym_set or "diarrhea" in sym_set or "vomiting" in sym_set:
        specialty = "Gastroenterologist" if severity["level"] in {"Moderate", "High"} else "General Physician"
    elif "headache" in sym_set and ("sensitivity_to_light" in sym_set or "dizziness" in sym_set or severity["level"] == "High"):
        specialty = "Neurologist"
    elif conditions:
        specialty = conditions[0].get("_specialty", "General Physician")
    else:
        specialty = "General Physician"

    loc = localize_doctor_rec(specialty, severity["level"], False, lang)
    return {
        "recommended": severity["level"] in {"Moderate", "High"} or len(sym_set) >= 2,
        "specialty": loc["specialty"],
        "urgency": loc["urgency"],
        "reason": loc["reason"],
        "emergency_override": False,
    }


def generate_follow_ups(
    symptom_ids: List[str],
    state: Dict[str, Any],
    language: str,
    is_emergency: bool,
) -> List[Dict[str, Any]]:
    if is_emergency or not symptom_ids:
        return []

    lang = _get_lang(language)
    asked = set(state.get("asked_fields", []))
    questions: List[Dict[str, Any]] = []

    def add_q(key: str):
        item = FOLLOW_UP_BANK[key]
        if item["field"] in asked:
            return
        questions.append(
            {
                "id": item["id"],
                "field": item["field"],
                "question": item["question"].get(lang, item["question"]["en"]),
                "options": item["options"].get(lang, item["options"]["en"]),
            }
        )

    if not state.get("duration"):
        add_q("duration")
    if not state.get("severity_hint"):
        add_q("severity")

    sym_set = set(symptom_ids)
    if ("headache" in sym_set or "dizziness" in sym_set) and len(questions) < 3:
        add_q("headache_extra")
    if ({"cough", "sore_throat", "runny_nose", "fever"} & sym_set) and len(questions) < 3:
        add_q("respiratory_extra")
    if ({"stomach_pain", "nausea", "vomiting", "diarrhea", "acidity"} & sym_set) and len(questions) < 3:
        add_q("gi_extra")
    if ("fatigue" in sym_set or "dizziness" in sym_set) and len(questions) < 3:
        add_q("fatigue_extra")
    if len(questions) < 2:
        add_q("pattern")

    return questions[:3]


def build_profile_considerations(
    symptom_ids: List[str],
    profile: Optional[Dict[str, Any]],
    language: str = "en",
) -> List[str]:
    if not profile or not profile.get("consent_given"):
        return []

    lang = _get_lang(language)
    notes: List[str] = []
    age_str = str(profile.get("age") or "").strip()
    if age_str.isdigit():
        age = int(age_str)
        if age >= 65:
            notes.append(PROFILE_NOTE_TEMPLATES["age_senior"][lang].format(age=age))
        elif age <= 12:
            notes.append(PROFILE_NOTE_TEMPLATES["age_child"][lang].format(age=age))

    conditions = [c.strip() for c in (profile.get("existing_conditions") or []) if c.strip()]
    if conditions:
        notes.append(PROFILE_NOTE_TEMPLATES["conditions"][lang].format(items=", ".join(conditions)))

    allergies = [a.strip() for a in (profile.get("allergies") or []) if a.strip()]
    if allergies:
        notes.append(PROFILE_NOTE_TEMPLATES["allergies"][lang].format(items=", ".join(allergies)))

    meds = [m.strip() for m in (profile.get("current_medications") or []) if m.strip()]
    if meds:
        notes.append(PROFILE_NOTE_TEMPLATES["medications"][lang].format(items=", ".join(meds)))

    return notes


def run_assessment(
    message: str,
    state: Dict[str, Any],
    language: str,
    profile_context: Optional[Dict[str, Any]] = None,
    override_symptoms: Optional[List[str]] = None,
    override_duration: Optional[str] = None,
    override_severity: Optional[str] = None,
    question_id: Optional[str] = None,
    follow_up_field: Optional[str] = None,
    follow_up_answer: Optional[str] = None,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    lang = _get_lang(language)
    copy = LOCALIZED_COPY[lang]
    disclaimer = copy["disclaimer"]

    new_state = {
        "symptoms": list(state.get("symptoms", [])),
        "duration": state.get("duration"),
        "severity_hint": state.get("severity_hint"),
        "turn_count": int(state.get("turn_count", 0)) + 1,
        "asked_fields": list(state.get("asked_fields", [])),
        "history_record_id": state.get("history_record_id"),
    }

    custom_labels: Dict[str, str] = {}

    # Handle explicit user edits to extracted symptoms
    if override_symptoms is not None:
        normalized: List[str] = []
        for s in override_symptoms:
            s_low = s.strip().lower()
            matched_id = None
            for item in SYMPTOM_CATALOG:
                if s_low == item["id"] or s_low == item["label"].lower() or any(s_low == syn.lower() for syn in item["synonyms"]):
                    matched_id = item["id"]
                    break
            if matched_id:
                if matched_id not in normalized:
                    normalized.append(matched_id)
            elif s.strip():
                # Keep custom user-added symptom cleanly without mutating global SYMPTOM_BY_ID
                custom_id = re.sub(r"[^a-z0-9_]+", "_", s_low).strip("_") or "custom"
                if custom_id not in normalized:
                    normalized.append(custom_id)
                    if custom_id not in SYMPTOM_BY_ID:
                        custom_labels[custom_id] = s.strip().title()
        new_state["symptoms"] = normalized
        if override_duration is not None:
            new_state["duration"] = override_duration or None
        if override_severity is not None:
            new_state["severity_hint"] = override_severity or None
    else:
        # Prefer explicit structured follow-up answer if supplied; otherwise fall back to splitting
        # legacy "<question> — <answer>" format so question wording is never parsed as symptoms.
        if follow_up_answer is not None and follow_up_answer.strip():
            parse_text = follow_up_answer.strip()
        elif " — " in message:
            parse_text = message.split(" — ", 1)[1].strip()
        else:
            parse_text = message.strip()

        # Record structured follow-up field as answered immediately
        resolved_field = follow_up_field
        if not resolved_field and question_id:
            for bank_item in FOLLOW_UP_BANK.values():
                if bank_item["id"] == question_id:
                    resolved_field = bank_item["field"]
                    break
        if resolved_field and resolved_field not in new_state["asked_fields"]:
            new_state["asked_fields"].append(resolved_field)

        # Skip symptom extraction when user explicitly answers negatively to a follow-up
        lowered_parse = parse_text.lower().strip()
        is_negative_followup = lowered_parse in {
            "no", "none", "none of these", "nope", "neither", "nothing",
            "kuch nahi", "inme se kuch nahi", "nahi",
            "ಯಾವುದೂ ಇಲ್ಲ", "ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲ", "ಇಲ್ಲ",
            "इनमें से कुछ नहीं", "कुछ नहीं", "नहीं",
        }
        extracted_now = [] if is_negative_followup else extract_symptoms(parse_text)
        sev_now = extract_severity_hint(parse_text)
        prospective_symptoms = list(new_state["symptoms"])
        for sym_id in extracted_now:
            if sym_id not in prospective_symptoms:
                prospective_symptoms.append(sym_id)

        # CRITICAL SAFETY: Emergency detection ALWAYS runs before greetings, medicine, or disease queries
        pre_emergency, _ = detect_emergency(
            "" if is_negative_followup else parse_text,
            prospective_symptoms,
            sev_now or new_state["severity_hint"],
        )

        if not pre_emergency:
            # Check greeting first (if no symptoms yet)
            if not new_state["symptoms"] and is_greeting(message):
                return {
                    "reply": copy["greeting_reply"],
                    "is_emergency": False,
                    "extracted_symptoms": [],
                    "duration": None,
                    "reported_severity": None,
                    "follow_up_questions": [],
                    "possible_conditions": [],
                    "symptom_relationships": None,
                    "severity_assessment": None,
                    "doctor_recommendation": None,
                    "medicine_info": None,
                    "disease_info": None,
                    "profile_considerations": [],
                    "disclaimer": disclaimer,
                    "should_save_history": False,
                }, new_state

            # Check in-chat Medicine Info query (only when no active symptom emergency)
            med = detect_medicine_query(message)
            if med and not extracted_now:
                med_out = localize_medicine(med, lang)
                return {
                    "reply": copy["medicine_intro"].format(name=med_out["name"]),
                    "is_emergency": False,
                    "extracted_symptoms": [],
                    "duration": localize_duration(new_state["duration"], lang),
                    "reported_severity": localize_intensity(new_state["severity_hint"], lang),
                    "follow_up_questions": [],
                    "possible_conditions": [],
                    "symptom_relationships": None,
                    "severity_assessment": None,
                    "doctor_recommendation": None,
                    "medicine_info": med_out,
                    "disease_info": None,
                    "profile_considerations": [],
                    "disclaimer": disclaimer,
                    "should_save_history": False,
                }, new_state

            # Check in-chat Disease Info query (explicit info-seeking intent like "Tell me about Migraine"
            # takes priority over symptom synonym overlap such as "migraine" -> "headache" or "uti")
            dis = detect_disease_query(parse_text)
            if dis:
                dis_out = localize_disease(dis, lang)
                return {
                    "reply": copy["disease_intro"].format(name=dis_out["name"]),
                    "is_emergency": False,
                    "extracted_symptoms": [],
                    "duration": localize_duration(new_state["duration"], lang),
                    "reported_severity": localize_intensity(new_state["severity_hint"], lang),
                    "follow_up_questions": [],
                    "possible_conditions": [],
                    "symptom_relationships": None,
                    "severity_assessment": None,
                    "doctor_recommendation": None,
                    "medicine_info": None,
                    "disease_info": dis_out,
                    "profile_considerations": [],
                    "disclaimer": disclaimer,
                    "should_save_history": False,
                }, new_state

        # Extract symptoms, duration, and severity from message
        new_state["symptoms"] = prospective_symptoms

        dur = extract_duration(parse_text)
        if dur:
            new_state["duration"] = dur
            if "duration" not in new_state["asked_fields"]:
                new_state["asked_fields"].append("duration")

        if sev_now:
            new_state["severity_hint"] = sev_now
            if "severity" not in new_state["asked_fields"]:
                new_state["asked_fields"].append("severity")

        if any(k in parse_text.lower() for k in ["continuous", "comes and goes", "occasional", "lagatar", "ನಿರಂತರ"]):
            if "pattern" not in new_state["asked_fields"]:
                new_state["asked_fields"].append("pattern")
        if any(k in parse_text.lower() for k in ["none of these", "kuch nahi", "ಯಾವುದೂ ಇಲ್ಲ", "इनमें से कुछ नहीं"]):
            for f in ["associated_neuro", "associated_resp", "associated_gi", "associated_fatigue"]:
                if f not in new_state["asked_fields"]:
                    new_state["asked_fields"].append(f)

    symptom_ids = new_state["symptoms"]

    # Check Emergency FIRST (overrides normal flow even if symptoms weren't in standard catalog)
    if override_symptoms is not None:
        emergency_scan_text = ""
    elif follow_up_answer is not None and follow_up_answer.strip():
        emergency_scan_text = follow_up_answer.strip()
    elif " — " in message:
        emergency_scan_text = message.split(" — ", 1)[1].strip()
    else:
        emergency_scan_text = message
    is_emergency, emergency_reason = detect_emergency(emergency_scan_text, symptom_ids, new_state["severity_hint"])

    if not symptom_ids and not is_emergency:
        profile_notes = build_profile_considerations([], profile_context, lang)
        gemini_general = generate_general_health_reply(
            user_message=message,
            language=lang,
            profile_considerations=profile_notes,
        )
        return {
            "reply": gemini_general or copy["unrecognized_reply"],
            "is_emergency": False,
            "extracted_symptoms": [],
            "duration": localize_duration(new_state["duration"], lang),
            "reported_severity": localize_intensity(new_state["severity_hint"], lang),
            "follow_up_questions": [],
            "possible_conditions": [],
            "symptom_relationships": None,
            "severity_assessment": None,
            "doctor_recommendation": None,
            "medicine_info": None,
            "disease_info": None,
            "profile_considerations": profile_notes,
            "disclaimer": disclaimer,
            "should_save_history": False,
        }, new_state

    loc_duration = localize_duration(new_state["duration"], lang)
    loc_intensity = localize_intensity(new_state["severity_hint"], lang)
    extracted_objects = [
        {
            "id": sid,
            "label": get_symptom_label(
                sid,
                SYMPTOM_BY_ID[sid]["label"] if sid in SYMPTOM_BY_ID else custom_labels.get(sid, sid.replace("_", " ").title()),
                lang,
            ),
            "category": SYMPTOM_BY_ID[sid]["category"] if sid in SYMPTOM_BY_ID else "Reported",
            "severity": loc_intensity,
            "duration": loc_duration,
        }
        for sid in symptom_ids
    ]

    conditions_raw = [] if is_emergency else predict_conditions(symptom_ids, lang)
    severity_assessment = assess_severity(
        symptom_ids=symptom_ids,
        duration=new_state["duration"],
        severity_hint=new_state["severity_hint"],
        conditions=conditions_raw,
        is_emergency=is_emergency,
        emergency_reason=emergency_reason,
        profile_context=profile_context,
        language=lang,
    )
    doctor_rec = recommend_doctor(symptom_ids, conditions_raw, severity_assessment, is_emergency, lang)
    relationships = None if is_emergency else build_symptom_relationships(symptom_ids, lang)
    follow_ups = generate_follow_ups(symptom_ids, new_state, lang, is_emergency)

    # Record asked follow-up fields so we don't repeat them endlessly
    for fq in follow_ups:
        if fq["field"] not in new_state["asked_fields"]:
            new_state["asked_fields"].append(fq["field"])

    # Clean internal keys from conditions
    possible_conditions = [
        {
            "name": c["name"],
            "likelihood": c["likelihood"],
            "reasoning": c["reasoning"],
            "associated_symptoms": c["associated_symptoms"],
            "matched_symptoms": c["matched_symptoms"],
        }
        for c in conditions_raw
    ]

    profile_notes = build_profile_considerations(symptom_ids, profile_context, lang)

    if is_emergency:
        # Emergency override ALWAYS uses immediate deterministic urgent care guidance
        reply_text = copy["emergency_reply"]
    else:
        if override_symptoms is not None:
            local_fallback_reply = copy["updated_intro"]
        else:
            symptom_names = ", ".join(e["label"] for e in extracted_objects)
            parts = [copy["symptom_intro"]]
            details = []
            if loc_duration:
                details.append(f"**{loc_duration}**")
            if loc_intensity:
                details.append(f"**{loc_intensity}**")
            if details:
                parts.append(" • ".join(details))
            elif symptom_names:
                parts.append(f"**{symptom_names}**")
            if follow_ups:
                parts.append(copy["followup_intro"])
            local_fallback_reply = "\n\n".join(parts)

        gemini_reply = generate_symptom_reply(
            user_message=message,
            language=lang,
            extracted_symptoms=extracted_objects,
            duration=loc_duration,
            reported_severity=loc_intensity,
            possible_conditions=possible_conditions,
            severity_assessment=severity_assessment,
            doctor_recommendation=doctor_rec,
            follow_up_questions=follow_ups,
            profile_considerations=profile_notes,
            is_symptom_update=(override_symptoms is not None),
        )
        reply_text = gemini_reply or local_fallback_reply

    return {
        "reply": reply_text,
        "is_emergency": is_emergency,
        "extracted_symptoms": extracted_objects,
        "duration": loc_duration,
        "reported_severity": loc_intensity,
        "follow_up_questions": follow_ups,
        "possible_conditions": possible_conditions,
        "symptom_relationships": relationships,
        "severity_assessment": severity_assessment,
        "doctor_recommendation": doctor_rec,
        "medicine_info": None,
        "disease_info": None,
        "profile_considerations": profile_notes,
        "disclaimer": disclaimer,
        "should_save_history": bool(symptom_ids or is_emergency),
    }, new_state
