"""
Medically accurate multilingual localization for AI HealthMate backend.
Supports English (en), Kannada (kn), Hindi (hi), and Hinglish (hinglish).
Preserves medicine names, scientific units, numerical lab values, and emergency urgency.
"""

from typing import Any, Dict, List, Optional

SUPPORTED_LANGUAGES = {"en", "kn", "hi", "hinglish"}


def normalize_lang(language: Optional[str]) -> str:
    return language if language in SUPPORTED_LANGUAGES else "en"


# ---------------------------------------------------------------------------
# 1. Symptom Labels (all 24 catalog symptoms)
# ---------------------------------------------------------------------------
SYMPTOM_LABELS: Dict[str, Dict[str, str]] = {
    "headache": {"en": "Headache", "kn": "ತಲೆನೋವು", "hi": "सिरदर्द", "hinglish": "Sir Dard (Headache)"},
    "fever": {"en": "Fever", "kn": "ಜ್ವರ", "hi": "बुखार", "hinglish": "Bukhar (Fever)"},
    "cough": {"en": "Cough", "kn": "ಕೆಮ್ಮು", "hi": "खांसी", "hinglish": "Khansi (Cough)"},
    "sore_throat": {"en": "Sore Throat", "kn": "ಗಂಟಲು ನೋವು", "hi": "गले में खराश", "hinglish": "Gale me Dard / Kharash"},
    "runny_nose": {"en": "Runny or Stuffy Nose", "kn": "ನೆಗಡಿ / ಮೂಗು ಕಟ್ಟುವುದು", "hi": "नाक बहना या बंद होना", "hinglish": "Naak Behna / Zukam"},
    "shortness_of_breath": {"en": "Shortness of Breath", "kn": "ಉಸಿರಾಟದ ತೊಂದರೆ", "hi": "सांस लेने में तकलीफ", "hinglish": "Saans Phoolna / Breathing Dikkat"},
    "chest_pain": {"en": "Chest Pain", "kn": "ಎದೆ ನೋವು", "hi": "सीने में दर्द", "hinglish": "Seene me Dard (Chest Pain)"},
    "stomach_pain": {"en": "Stomach / Abdominal Pain", "kn": "ಹೊಟ್ಟೆ ನೋವು", "hi": "पेट दर्द", "hinglish": "Pet Dard (Stomach Pain)"},
    "nausea": {"en": "Nausea", "kn": "ವಾಕರಿಕೆ", "hi": "मतली / जी मिचलाना", "hinglish": "Matli / Nausea"},
    "vomiting": {"en": "Vomiting", "kn": "ವಾಂತಿ", "hi": "उल्टी", "hinglish": "Ulti (Vomiting)"},
    "diarrhea": {"en": "Diarrhea / Loose Stools", "kn": "ಭೇದಿ", "hi": "दस्त", "hinglish": "Dast / Loose Motion"},
    "acidity": {"en": "Heartburn / Acidity", "kn": "ಆಮ್ಲೀಯತೆ / ಎದೆ ಉರಿ", "hi": "एसिडिटी / सीने में जलन", "hinglish": "Acidity / Seene me Jalan"},
    "fatigue": {"en": "Fatigue / Weakness", "kn": "ಆಯಾಸ / ದೌರ್ಬಲ್ಯ", "hi": "थकान / कमजोरी", "hinglish": "Thakan / Kamzori"},
    "dizziness": {"en": "Dizziness / Lightheadedness", "kn": "ತಲೆಸುತ್ತು", "hi": "चक्कर आना", "hinglish": "Chakkar Aana (Dizziness)"},
    "body_ache": {"en": "Body / Muscle Aches", "kn": "ಮೈಕೈ ನೋವು", "hi": "बदन दर्द / मांसपेशियों में दर्द", "hinglish": "Badan Dard (Body Ache)"},
    "skin_rash": {"en": "Skin Rash / Itching", "kn": "ಚರ್ಮದ ದದ್ದು / ತುರಿಕೆ", "hi": "त्वचा पर चकत्ते / खुजली", "hinglish": "Skin Rash / Khujli"},
    "burning_urination": {"en": "Burning / Painful Urination", "kn": "ಮೂತ್ರ ವಿಸರ್ಜನೆಯಲ್ಲಿ ಉರಿ", "hi": "पेशाब में जलन", "hinglish": "Peshab me Jalan"},
    "palpitations": {"en": "Heart Palpitations / Rapid Heartbeat", "kn": "ವೇಗದ ಎದೆ ಬಡಿತ", "hi": "दिल की तेज धड़कन", "hinglish": "Tez Dil ki Dhadkan"},
    "sensitivity_to_light": {"en": "Sensitivity to Light / Sound", "kn": "ಬೆಳಕು / ಶಬ್ದಕ್ಕೆ ಸೂಕ್ಷ್ಮತೆ", "hi": "तेज रोशनी / आवाज से परेशानी", "hinglish": "Tez Roshni se Dikkat"},
    "sweating": {"en": "Excessive / Cold Sweating", "kn": "ಅತಿಯಾದ / ತಣ್ಣನೆಯ ಬೆವರು", "hi": "अधिक / ठंडा पसीना", "hinglish": "Zyada / Thanda Pasina"},
    "stiff_neck": {"en": "Stiff Neck", "kn": "ಕುತ್ತಿಗೆ ಬಿಗಿತ", "hi": "गर्दन में अकड़न", "hinglish": "Gardan me Akdan (Stiff Neck)"},
    "pelvic_pain": {"en": "Pelvic / Lower Abdominal Pain", "kn": "ಕೆಳ ಹೊಟ್ಟೆ / ಶ್ರೋಣಿಯ ನೋವು", "hi": "निचले पेट में दर्द", "hinglish": "Nichle Pet me Dard"},
    "facial_pressure": {"en": "Facial / Sinus Pressure", "kn": "ಮುಖ / ಸೈನಸ್ ಒತ್ತಡ", "hi": "चेहरे / साइनस में दबाव", "hinglish": "Sinus / Chehre me Pressure"},
    "loss_of_appetite": {"en": "Loss of Appetite", "kn": "ಹಸಿವು ಇಲ್ಲದಿರುವುದು", "hi": "भूख न लगना", "hinglish": "Bhookh na Lagna"},
}


def get_symptom_label(symptom_id: str, fallback: str, lang: str) -> str:
    l = normalize_lang(lang)
    if symptom_id in SYMPTOM_LABELS:
        return SYMPTOM_LABELS[symptom_id].get(l, SYMPTOM_LABELS[symptom_id]["en"])
    return fallback


# ---------------------------------------------------------------------------
# 2. Duration & Intensity Labels
# ---------------------------------------------------------------------------
DURATION_LABELS = {
    "Started today / < 24 hours": {
        "kn": "ಇಂದು ಪ್ರಾರಂಭವಾಯಿತು (< 24 ಗಂಟೆ)",
        "hi": "आज शुरू हुआ (< 24 घंटे)",
        "hinglish": "Aaj shuru hua (< 24 hours)",
    },
    "1–3 days": {
        "kn": "1–3 ದಿನಗಳು",
        "hi": "1–3 दिन",
        "hinglish": "1–3 din",
    },
    "4–7 days": {
        "kn": "4–7 ದಿನಗಳು",
        "hi": "4–7 दिन",
        "hinglish": "4–7 din",
    },
    "More than a week": {
        "kn": "ಒಂದು ವಾರಕ್ಕಿಂತ ಹೆಚ್ಚು",
        "hi": "एक हफ्ते से अधिक",
        "hinglish": "1 hafte se zyada",
    },
}

INTENSITY_LABELS = {
    "Mild": {"kn": "ಸೌಮ್ಯ", "hi": "हल्का", "hinglish": "Mild (Halka)"},
    "Moderate": {"kn": "ಮಧ್ಯಮ", "hi": "मध्यम", "hinglish": "Moderate (Madhyam)"},
    "Severe": {"kn": "ತೀವ್ರ", "hi": "गंभीर", "hinglish": "Severe (Tez)"},
}


def localize_duration(dur: Optional[str], lang: str) -> Optional[str]:
    l = normalize_lang(lang)
    if not dur or l == "en":
        return dur
    return DURATION_LABELS.get(dur, {}).get(l, dur)


def localize_intensity(sev: Optional[str], lang: str) -> Optional[str]:
    l = normalize_lang(lang)
    if not sev or l == "en":
        return sev
    return INTENSITY_LABELS.get(sev, {}).get(l, sev)


# ---------------------------------------------------------------------------
# 3. Likelihood Categories
# ---------------------------------------------------------------------------
LIKELIHOOD_LABELS = {
    "Higher possibility": {
        "en": "Higher possibility",
        "kn": "ಹೆಚ್ಚಿನ ಸಾಧ್ಯತೆ",
        "hi": "अधिक संभावना",
        "hinglish": "Zyada Sambhavna",
    },
    "Moderate": {
        "en": "Moderate",
        "kn": "ಮಧ್ಯಮ ಸಾಧ್ಯತೆ",
        "hi": "मध्यम संभावना",
        "hinglish": "Moderate Sambhavna",
    },
    "Low": {
        "en": "Low",
        "kn": "ಕಡಿಮೆ ಸಾಧ್ಯತೆ",
        "hi": "कम संभावना",
        "hinglish": "Kam Sambhavna",
    },
}


def localize_likelihood(likelihood: str, lang: str) -> str:
    l = normalize_lang(lang)
    return LIKELIHOOD_LABELS.get(likelihood, {}).get(l, likelihood)


# ---------------------------------------------------------------------------
# 4. Conditions Localization (all 18 clinical conditions)
# ---------------------------------------------------------------------------
CONDITION_TRANSLATIONS: Dict[str, Dict[str, Dict[str, Any]]] = {
    "viral_uri": {
        "kn": {
            "name": "ವೈರಲ್ ಶ್ವಾಸಕೋಶದ ಮೇಲ್ಭಾಗದ ಸೋಂಕು (ಸಾಮಾನ್ಯ ಶೀತ)",
            "reasoning": "ಗಂಟಲು ನೋವು, ನೆಗಡಿ ಅಥವಾ ಕೆಮ್ಮಿನ ಸಂಯೋಜನೆಯು ಸಾಮಾನ್ಯವಾಗಿ ಸೌಮ್ಯ ವೈರಲ್ ಶೀತದ ಲಕ್ಷಣವಾಗಿದೆ.",
            "associated": ["ನೆಗಡಿ / ಮೂಗು ಕಟ್ಟುವುದು", "ಗಂಟಲು ನೋವು", "ಸೌಮ್ಯ ಕೆಮ್ಮು", "ಸೀನುವಿಕೆ", "ಕಡಿಮೆ ಜ್ವರ"],
        },
        "hi": {
            "name": "वायरल ऊपरी श्वसन संक्रमण (सामान्य जुकाम)",
            "reasoning": "गले में खराश, नाक बंद होना या खांसी का संयोजन आमतौर पर सामान्य वायरल जुकाम से मेल खाता है।",
            "associated": ["नाक बहना या बंद होना", "गले में खराश", "हल्की खांसी", "छींक आना", "हल्का बुखार"],
        },
        "hinglish": {
            "name": "Viral Upper Respiratory Infection (Common Cold / Zukam)",
            "reasoning": "Gale me kharash, zukam ya halki khansi ka combination aam taur par viral cold ki taraf ishara karta hai.",
            "associated": ["Naak behna / band hona", "Gale me kharash", "Halki khansi", "Chheenk aana", "Halka bukhar"],
        },
    },
    "influenza": {
        "kn": {
            "name": "ಇನ್‌ಫ್ಲುಯೆಂಜಾ (ಋತುಮಾನದ ಫ್ಲೂ)",
            "reasoning": "ಜ್ವರದೊಂದಿಗೆ ತಲೆನೋವು, ಆಯಾಸ, ಮೈಕೈ ನೋವು ಅಥವಾ ಕೆಮ್ಮು ಇರುವುದು ಋತುಮಾನದ ಫ್ಲೂ ಲಕ್ಷಣಗಳಿಗೆ ಹೊಂದುತ್ತದೆ.",
            "associated": ["ಹಠಾತ್ ಜ್ವರ", "ಮೈಕೈ ನೋವು", "ಒಣ ಕೆಮ್ಮು", "ತಲೆನೋವು", "ಚಳಿ ಮತ್ತು ಸುಸ್ತು"],
        },
        "hi": {
            "name": "इन्फ्लूएंजा (मौसमी फ्लू)",
            "reasoning": "बुखार के साथ सिरदर्द, थकान, बदन दर्द या खांसी मौसमी फ्लू के सामान्य लक्षण हैं।",
            "associated": ["अचानक बुखार", "बदन दर्द", "सूखी खांसी", "सिरदर्द", "कंपकंपी और थकान"],
        },
        "hinglish": {
            "name": "Influenza (Seasonal Flu)",
            "reasoning": "Bukhar ke saath sir dard, thakan, badan dard ya khansi seasonal flu ke common lakshan hote hain.",
            "associated": ["Achanak bukhar", "Badan dard", "Sookhi khansi", "Sir dard", "Thand lagna aur thakan"],
        },
    },
    "migraine": {
        "kn": {
            "name": "ಮೈಗ್ರೇನ್ (ಅರೆತಲೆನೋವು)",
            "reasoning": "ತಲೆನೋವಿನೊಂದಿಗೆ ವಾಕರಿಕೆ, ತಲೆಸುತ್ತು ಅಥವಾ ಬೆಳಕಿಗೆ ಸೂಕ್ಷ್ಮತೆ ಇರುವುದು ಮೈಗ್ರೇನ್ ಲಕ್ಷಣವಾಗಿದೆ.",
            "associated": ["ಒಂದು ಬದಿಯ ತೀವ್ರ ತಲೆನೋವು", "ವಾಕರಿಕೆ", "ಬೆಳಕು/ಶಬ್ದಕ್ಕೆ ಸೂಕ್ಷ್ಮತೆ", "ದೃಷ್ಟಿ ಮಂಜಾಗುವುದು"],
        },
        "hi": {
            "name": "माइग्रेन (आधाशीशी)",
            "reasoning": "सिरदर्द के साथ मतली, चक्कर या तेज रोशनी से परेशानी माइग्रेन के प्रमुख लक्षण हैं।",
            "associated": ["एक तरफ तेज सिरदर्द", "मतली", "रोशनी/आवाज से परेशानी", "धुंधला दिखना"],
        },
        "hinglish": {
            "name": "Migraine",
            "reasoning": "Sir dard ke saath nausea, chakkar ya tez roshni se dikkat migraine ka classic pattern hai.",
            "associated": ["Ek side tez sir dard", "Matli / Nausea", "Light/Sound sensitivity", "Visual aura"],
        },
    },
    "tension_headache": {
        "kn": {
            "name": "ಒತ್ತಡದ ತಲೆನೋವು (Tension Headache)",
            "reasoning": "ತೀವ್ರ ನರಸಂಬಂಧಿ ಚಿಹ್ನೆಗಳಿಲ್ಲದ ಸೌಮ್ಯ ತಲೆನೋವು ಒತ್ತಡ, ಆಯಾಸ ಅಥವಾ ನೀರಿನ ಕೊರತೆಯಿಂದ ಉಂಟಾಗಬಹುದು.",
            "associated": ["ತಲೆಯ ಸುತ್ತ ಒತ್ತಡ", "ಕುತ್ತಿಗೆ/ಭುಜದ ಬಿಗಿತ", "ಕಣ್ಣಿನ ಆಯಾಸ", "ಮಾನಸಿಕ ಒತ್ತಡ"],
        },
        "hi": {
            "name": "तनावजनित सिरदर्द (Tension Headache)",
            "reasoning": "बिना गंभीर संकेतों का हल्का सिरदर्द अक्सर तनाव, थकान, खराब मुद्रा या पानी की कमी से होता है।",
            "associated": ["सिर पर दबाव जैसा दर्द", "गर्दन/कंधे में जकड़न", "आंखों की थकान", "तनाव"],
        },
        "hinglish": {
            "name": "Tension-Type Headache",
            "reasoning": "Bina severe warning signs ka halka sir dard aksar stress, thakan, posture ya dehydration se hota hai.",
            "associated": ["Sir me halka pressure", "Gardan/kandhe me tightness", "Eye strain", "Stress ya thakan"],
        },
    },
    "gastroenteritis": {
        "kn": {
            "name": "ತೀವ್ರ ಗ್ಯಾಸ್ಟ್ರೋಎಂಟರೈಟಿಸ್ (ಹೊಟ್ಟೆಯ ಸೋಂಕು)",
            "reasoning": "ಹೊಟ್ಟೆ ನೋವಿನೊಂದಿಗೆ ವಾಕರಿಕೆ, ವಾಂತಿ ಅಥವಾ ಭೇದಿ ಇರುವುದು ಜೀರ್ಣಾಂಗದ ಸೋಂಕನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
            "associated": ["ಹೊಟ್ಟೆ ಸೆಳೆತ", "ವಾಕರಿಕೆ / ವಾಂತಿ", "ಭೇದಿ", "ಸೌಮ್ಯ ಜ್ವರ", "ನಿರ್ಜಲೀಕರಣದ ಅಪಾಯ"],
        },
        "hi": {
            "name": "तीव्र गैस्ट्रोएंटेराइटिस (पेट का संक्रमण)",
            "reasoning": "पेट दर्द के साथ मतली, उल्टी या दस्त वायरल या दूषित भोजन से होने वाले पेट के संक्रमण के संकेत हैं।",
            "associated": ["पेट में ऐंठन", "मतली या उल्टी", "पतले दस्त", "हल्का बुखार", "डिहाइड्रेशन का खतरा"],
        },
        "hinglish": {
            "name": "Acute Gastroenteritis (Stomach Flu / Pet ka Infection)",
            "reasoning": "Pet dard ke saath matli, ulti ya loose motion viral ya foodborne stomach infection ke lakshan hain.",
            "associated": ["Pet me marod", "Nausea ya ulti", "Loose stools", "Halka bukhar", "Dehydration ka risk"],
        },
    },
    "gerd_gastritis": {
        "kn": {
            "name": "ಆಮ್ಲೀಯತೆ (GERD) / ಗ್ಯಾಸ್ಟ್ರೈಟಿಸ್",
            "reasoning": "ಹೊಟ್ಟೆಯ ಮೇಲ್ಭಾಗದಲ್ಲಿ ನೋವು, ಆಮ್ಲೀಯತೆ ಅಥವಾ ಊಟದ ನಂತರ ಎದೆ ಉರಿ ಗ್ಯಾಸ್ಟ್ರೈಟಿಸ್ ಅಥವಾ ಆಸಿಡ್ ರಿಫ್ಲಕ್ಸ್ ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
            "associated": ["ಹೊಟ್ಟೆಯ ಮೇಲ್ಭಾಗದಲ್ಲಿ ಉರಿ", "ಊಟದ ನಂತರ ಎದೆ ಉರಿ", "ಹೊಟ್ಟೆ ಉಬ್ಬರ", "ಹುಳಿ ತೇಗು"],
        },
        "hi": {
            "name": "एसिड रिफ्लक्स (GERD) / गैस्ट्राइटिस",
            "reasoning": "ऊपरी पेट में दर्द, एसिडिटी या भोजन के बाद जलन पेट की परत में जलन या एसिड रिफ्लक्स दर्शाती है।",
            "associated": ["ऊपरी पेट में जलन", "भोजन के बाद सीने में जलन", "पेट फूलना", "खट्टी डकार"],
        },
        "hinglish": {
            "name": "Acid Reflux (GERD) / Gastritis",
            "reasoning": "Upar pet me dard, acidity ya khaane ke baad jalan acid reflux ya gastritis ki taraf ishara karta hai.",
            "associated": ["Upar pet me jalan", "Khaane ke baad heartburn", "Bloating / gas", "Khatti dakaar"],
        },
    },
    "dehydration_hypoglycemia": {
        "kn": {
            "name": "ನಿರ್ಜಲೀಕರಣ (Dehydration) ಅಥವಾ ಕಡಿಮೆ ರಕ್ತದ ಸಕ್ಕರೆ",
            "reasoning": "ತಲೆಸುತ್ತು, ಆಯಾಸ, ತಲೆನೋವು ಅಥವಾ ಬೆವರು ನೀರಿನ ಕೊರತೆ ಅಥವಾ ರಕ್ತದ ಸಕ್ಕರೆ ಇಳಿಕೆಯಿಂದ ಉಂಟಾಗಬಹುದು.",
            "associated": ["ಎದ್ದು ನಿಂತಾಗ ತಲೆಸುತ್ತು", "ದೌರ್ಬಲ್ಯ", "ಬಾಯಿ ಒಣಗುವುದು", "ತಲೆನೋವು", "ನಡುಕ"],
        },
        "hi": {
            "name": "डिहाइड्रेशन (पानी की कमी) या लो ब्लड शुगर",
            "reasoning": "चक्कर के साथ थकान, सिरदर्द या पसीना पानी की कमी, इलेक्ट्रोलाइट असंतुलन या लो शुगर से हो सकता है।",
            "associated": ["खड़े होने पर चक्कर", "कमजोरी", "मुंह सूखना", "सिरदर्द", "कंपकंपी"],
        },
        "hinglish": {
            "name": "Dehydration ya Low Blood Sugar",
            "reasoning": "Chakkar ke saath thakan, sir dard ya pasina kam paani peene ya blood sugar girne se ho sakta hai.",
            "associated": ["Khade hone par chakkar", "Kamzori", "Muh sookhna", "Sir dard", "Haath kaanpna"],
        },
    },
    "anemia": {
        "kn": {
            "name": "ಕಬ್ಬಿಣಾಂಶದ ಕೊರತೆಯ ರಕ್ತಹೀನತೆ (Anemia)",
            "reasoning": "ನಿರಂತರ ಆಯಾಸದೊಂದಿಗೆ ತಲೆಸುತ್ತು ಅಥವಾ ಉಸಿರಾಟದ ತೊಂದರೆ ಕಡಿಮೆ ಹಿಮೋಗ್ಲೋಬಿನ್ ಮಟ್ಟಕ್ಕೆ ಸಂಬಂಧಿಸಿರಬಹುದು.",
            "associated": ["ನಿರಂತರ ಆಯಾಸ", "ತಲೆಸುತ್ತು", "ಬಿಳಿಚಿಕೊಂಡ ಚರ್ಮ", "ಶ್ರಮದಲ್ಲಿ ವೇಗದ ಎದೆ ಬಡಿತ"],
        },
        "hi": {
            "name": "आयरन की कमी से एनीमिया (रक्त की कमी)",
            "reasoning": "लगातार थकान के साथ चक्कर या थोड़ी मेहनत में सांस फूलना कम हीमोग्लोबिन का संकेत हो सकता है।",
            "associated": ["लगातार थकान", "चक्कर आना", "त्वचा का पीलापन", "मेहनत पर तेज धड़कन"],
        },
        "hinglish": {
            "name": "Iron-Deficiency Anemia (Khoon ki Kami)",
            "reasoning": "Lagatar thakan ke saath chakkar ya saans phoolna kam hemoglobin level se juda ho sakta hai.",
            "associated": ["Lagatar thakan", "Chakkar aana", "Skin pale dikhna", "Thodi mehnat par tez dhadkan"],
        },
    },
    "bppv_vertigo": {
        "kn": {
            "name": "ವರ್ಟಿಗೋ (BPPV) / ಒಳಕಿವಿಯ ಸಮತೋಲನ ಸಮಸ್ಯೆ",
            "reasoning": "ತಲೆ ತಿರುಗುವ ಅನುಭವ ಮತ್ತು ವಾಕರಿಕೆ ಒಳಕಿವಿಯ ಸಮತೋಲನದ ವ್ಯತ್ಯಾಸದಿಂದ ಬರಬಹುದು.",
            "associated": ["ಸುತ್ತುವ ಅನುಭವ", "ತಲೆ ತಿರುಗಿಸಿದಾಗ ಹೆಚ್ಚಾಗುವುದು", "ಸಮತೋಲನ ತಪ್ಪುವುದು", "ವಾಕರಿಕೆ"],
        },
        "hi": {
            "name": "वर्टिगो (BPPV) / भीतरी कान का संतुलन विकार",
            "reasoning": "सिर घूमने जैसा चक्कर और मतली भीतरी कान के संतुलन तंत्र की समस्या से हो सकता है।",
            "associated": ["कमरा घूमने जैसा लगना", "सिर हिलाने पर चक्कर", "संतुलन बिगड़ना", "मतली"],
        },
        "hinglish": {
            "name": "Positional Vertigo (BPPV) / Inner Ear Balance Issue",
            "reasoning": "Sir ghoomne jaisa chakkar aur matli inner ear balance problem ki wajah se ho sakta hai.",
            "associated": ["Room ghoomna", "Sar hilane par chakkar", "Balance kam lagna", "Matli"],
        },
    },
    "acute_sinusitis": {
        "kn": {
            "name": "ತೀವ್ರ ಸೈನಸೈಟಿಸ್ (Acute Sinusitis)",
            "reasoning": "ಮೂಗು ಕಟ್ಟುವಿಕೆಯೊಂದಿಗೆ ಮುಖ ಅಥವಾ ಹಣೆಯ ಒತ್ತಡ ಸೈನಸ್ ಉರಿಯೂತವನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
            "associated": ["ಕಣ್ಣು/ಹಣೆಯ ಸುತ್ತ ಒತ್ತಡ", "ಮೂಗು ಕಟ್ಟುವುದು", "ಗಂಟಲಿನಲ್ಲಿ ಕಫ", "ತಲೆನೋವು"],
        },
        "hi": {
            "name": "तीव्र साइनसाइटिस (Acute Sinusitis)",
            "reasoning": "नाक बंद होने के साथ चेहरे या माथे पर दबाव साइनस में सूजन का संकेत है।",
            "associated": ["आंखों/माथे के पास दबाव", "नाक बंद होना", "गले में कफ गिरना", "सिरदर्द"],
        },
        "hinglish": {
            "name": "Acute Sinusitis",
            "reasoning": "Naak band hone ke saath chehre ya maathe me pressure sinus inflammation ka sign ho sakta hai.",
            "associated": ["Aankhon/maathe ke paas pressure", "Naak band hona", "Post-nasal drip", "Sir dard"],
        },
    },
    "allergic_rhinitis": {
        "kn": {
            "name": "ಅಲರ್ಜಿಕ್ ರೈನೈಟಿಸ್ (ಋತುಮಾನದ ಅಲರ್ಜಿ)",
            "reasoning": "ಹೆಚ್ಚಿನ ಜ್ವರವಿಲ್ಲದೆ ಸತತ ಸೀನುವಿಕೆ, ನೆಗಡಿ ಅಥವಾ ಗಂಟಲು ಕೆರೆತ ಅಲರ್ಜಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
            "associated": ["ಸೀನುವಿಕೆ", "ಕಣ್ಣು/ಮೂಗಿನ ತುರಿಕೆ", "ನೀರಿನಂತಹ ನೆಗಡಿ", "ಗಂಟಲು ಕೆರೆತ"],
        },
        "hi": {
            "name": "एलर्जिक राइनाइटिस (मौसमी एलर्जी)",
            "reasoning": "तेज बुखार के बिना लगातार छींक, नाक बहना या गले में हल्की खराश एलर्जी का संकेत है।",
            "associated": ["लगातार छींक", "आंख या नाक में खुजली", "पतला पानी जैसा जुकाम", "गले में खुजली"],
        },
        "hinglish": {
            "name": "Allergic Rhinitis (Seasonal Allergy)",
            "reasoning": "Bina tez bukhar ke lagatar chheenk, zukam ya gale me kharash allergy ki taraf ishara karta hai.",
            "associated": ["Lagatar chheenk", "Aankh/naak me khujli", "Paani jaisa zukam", "Gale me khujli"],
        },
    },
    "dengue_viral": {
        "kn": {
            "name": "ಡೆಂಗ್ಯೂ ಮಾದರಿಯ ವೈರಲ್ ಜ್ವರ",
            "reasoning": "ಹೆಚ್ಚಿನ ಜ್ವರದೊಂದಿಗೆ ತೀವ್ರ ಮೈಕೈ ನೋವು, ತಲೆನೋವು ಅಥವಾ ದದ್ದು ಇದ್ದರೆ ವೈದ್ಯಕೀಯ ಪರೀಕ್ಷೆ ಅಗತ್ಯ.",
            "associated": ["ಹೆಚ್ಚಿನ ಜ್ವರ", "ತೀವ್ರ ಕೀಲು/ಮಾಂಸಖಂಡ ನೋವು", "ಕಣ್ಣಿನ ಹಿಂದೆ ನೋವು", "ಚರ್ಮದ ದದ್ದು", "ವಾಕರಿಕೆ"],
        },
        "hi": {
            "name": "डेंगू जैसा वायरल बुखार",
            "reasoning": "तेज बुखार के साथ अत्यधिक बदन दर्द, सिरदर्द या चकत्ते होने पर डॉक्टर से जांच आवश्यक है।",
            "associated": ["तेज बुखार", "जोड़ों/मांसपेशियों में तेज दर्द", "आंखों के पीछे दर्द", "त्वचा पर चकत्ते", "मतली"],
        },
        "hinglish": {
            "name": "Dengue-like Viral Fever",
            "reasoning": "Tez bukhar ke saath zyada badan dard, sir dard ya rash hone par doctor se test karwana zaroori hai.",
            "associated": ["Tez bukhar", "Jodon/body me tez dard", "Aankhon ke peeche dard", "Skin rash", "Nausea"],
        },
    },
    "uti": {
        "kn": {
            "name": "ಮೂತ್ರನಾಳದ ಸೋಂಕು (UTI)",
            "reasoning": "ಮೂತ್ರ ವಿಸರ್ಜನೆಯಲ್ಲಿ ಉರಿ ಮತ್ತು ಕೆಳ ಹೊಟ್ಟೆಯ ತೊಂದರೆ ಮೂತ್ರನಾಳದ ಸೋಂಕಿನ ಪ್ರಮುಖ ಲಕ್ಷಣವಾಗಿದೆ.",
            "associated": ["ಮೂತ್ರದಲ್ಲಿ ಉರಿ", "ಪದೇ ಪದೇ ಮೂತ್ರ ವಿಸರ್ಜನೆ", "ಕೆಳ ಹೊಟ್ಟೆ ನೋವು", "ಮಬ್ಬಾದ ಮೂತ್ರ"],
        },
        "hi": {
            "name": "मूत्र मार्ग संक्रमण (UTI)",
            "reasoning": "पेशाब में जलन या दर्द के साथ निचले पेट में तकलीफ UTI का प्रमुख लक्षण है।",
            "associated": ["पेशाब में जलन", "बार-बार पेशाब लगना", "निचले पेट में दबाव", "धुंधला पेशाब"],
        },
        "hinglish": {
            "name": "Urinary Tract Infection (UTI)",
            "reasoning": "Peshab me jalan aur nichle pet me dard UTI ka strong sign hota hai.",
            "associated": ["Peshab me jalan", "Baar-baar urine aana", "Nichle pet me discomfort", "Cloudy urine"],
        },
    },
    "contact_dermatitis": {
        "kn": {
            "name": "ಕಾಂಟ್ಯಾಕ್ಟ್ ಡರ್ಮಟೈಟಿಸ್ / ಚರ್ಮದ ಅಲರ್ಜಿ",
            "reasoning": "ಚರ್ಮದ ತುರಿಕೆ, ಕೆಂಪು ದದ್ದು ಸಾಬೂನು, ಬಟ್ಟೆ ಅಥವಾ ಅಲರ್ಜಿ ಕಾರಕಗಳ ಸಂಪರ್ಕದಿಂದ ಉಂಟಾಗಬಹುದು.",
            "associated": ["ತುರಿಕೆಯ ಕೆಂಪು ಕಲೆಗಳು", "ಒಣ ಚರ್ಮ", "ಸಣ್ಣ ಗುಳ್ಳೆಗಳು", "ಅಲರ್ಜಿ ಪ್ರಚೋದನೆ"],
        },
        "hi": {
            "name": "कॉन्टैक्ट डर्मेटाइटिस / त्वचा की एलर्जी",
            "reasoning": "खुजलीदार लाल चकत्ते अक्सर साबुन, कपड़े या किसी एलर्जी कारक के संपर्क से होते हैं।",
            "associated": ["खुजलीदार लाल धब्बे", "सूखी या सूजी त्वचा", "छोटे दाने", "एलर्जी के संपर्क से बढ़ना"],
        },
        "hinglish": {
            "name": "Contact Dermatitis / Skin Allergy",
            "reasoning": "Khujli wale red patches ya rash aksar soap, kapde ya allergy triggers ke contact se hote hain.",
            "associated": ["Khujli wale red patches", "Dry skin", "Chhote daane", "Allergy trigger"],
        },
    },
    "asthma_bronchitis": {
        "kn": {
            "name": "ಅಸ್ತಮಾ ಉಲ್ಬಣ ಅಥವಾ ತೀವ್ರ ಬ್ರಾಂಕೈಟಿಸ್",
            "reasoning": "ಕೆಮ್ಮಿನೊಂದಿಗೆ ಉಸಿರಾಟದ ತೊಂದರೆ ಅಥವಾ ಎದೆಯ ಬಿಗಿತ ಶ್ವಾಸನಾಳದ ಉರಿಯೂತವನ್ನು ಸೂಚಿಸಬಹುದು.",
            "associated": ["ಉಸಿರಿನ ಸೀಟಿ ಶಬ್ದ", "ಎದೆಯ ಬಿಗಿತ", "ನಿರಂತರ ಕೆಮ್ಮು", "ಉಸಿರಾಟದ ತೊಂದರೆ"],
        },
        "hi": {
            "name": "अस्थमा का दौरा या तीव्र ब्रोंकाइटिस",
            "reasoning": "खांसी के साथ सांस फूलना या सीने में जकड़न श्वासनली में सूजन का संकेत हो सकता है।",
            "associated": ["सांस में घरघराहट", "सीने में जकड़न", "लगातार खांसी", "सांस लेने में तकलीफ"],
        },
        "hinglish": {
            "name": "Asthma Flare-up ya Acute Bronchitis",
            "reasoning": "Khansi ke saath saans phoolna ya seene me jakdan airway inflammation ka sign ho sakta hai.",
            "associated": ["Wheezing", "Seene me jakdan", "Lagatar khansi", "Saans phoolna"],
        },
    },
    "cardiac_evaluation": {
        "kn": {
            "name": "ಹೃದಯರಕ್ತನಾಳದ ವೈದ್ಯಕೀಯ ಮೌಲ್ಯಮಾಪನ ಅಗತ್ಯ",
            "reasoning": "ಎದೆ ನೋವಿನೊಂದಿಗೆ ವೇಗದ ಎದೆ ಬಡಿತ, ಉಸಿರಾಟದ ತೊಂದರೆ ಅಥವಾ ಬೆವರು ಇದ್ದರೆ ತಕ್ಷಣ ಹೃದಯ ತಪಾಸಣೆ ಅಗತ್ಯ.",
            "associated": ["ಎದೆಯ ಒತ್ತಡ ಅಥವಾ ಬಿಗಿತ", "ಉಸಿರಾಟದ ತೊಂದರೆ", "ಬೆವರು", "ವೇಗದ ಎದೆ ಬಡಿತ"],
        },
        "hi": {
            "name": "हृदय संबंधी चिकित्सकीय जांच आवश्यक",
            "reasoning": "सीने में तकलीफ के साथ तेज धड़कन, सांस फूलना या पसीना आने पर समय पर हृदय जांच जरूरी है।",
            "associated": ["सीने में दबाव या जकड़न", "सांस फूलना", "पसीना आना", "तेज धड़कन"],
        },
        "hinglish": {
            "name": "Cardiovascular / Heart Evaluation Zaroori",
            "reasoning": "Seene me dard ke saath tez dhadkan, saans phoolna ya pasina aane par timely heart checkup zaroori hai.",
            "associated": ["Seene me pressure", "Saans phoolna", "Pasina", "Tez dhadkan"],
        },
    },
    "gynecological_pain": {
        "kn": {
            "name": "ಋತುಚಕ್ರದ ನೋವು / ಶ್ರೋಣಿಯ ತೊಂದರೆ",
            "reasoning": "ಕೆಳ ಹೊಟ್ಟೆ ಅಥವಾ ಶ್ರೋಣಿಯ ಸೆಳೆತವು ಋತುಚಕ್ರದ ನೋವು ಅಥವಾ ಸ್ತ್ರೀರೋಗ ಕಾರಣಗಳಿಗೆ ಸಂಬಂಧಿಸಿರಬಹುದು.",
            "associated": ["ಕೆಳ ಹೊಟ್ಟೆ ಸೆಳೆತ", "ಬೆನ್ನು ನೋವು", "ಆಯಾಸ", "ವಾಕರಿಕೆ"],
        },
        "hi": {
            "name": "मासिक धर्म दर्द / निचले पेट की तकलीफ",
            "reasoning": "निचले पेट या पेल्विक क्षेत्र में ऐंठन पीरियड्स या अन्य स्त्री रोग कारणों से हो सकती है।",
            "associated": ["निचले पेट में ऐंठन", "कमर दर्द", "थकान", "मतली"],
        },
        "hinglish": {
            "name": "Dysmenorrhea / Pelvic Discomfort",
            "reasoning": "Nichle pet ya pelvic area me cramps periods ya gynecological reasons se ho sakte hain.",
            "associated": ["Nichle pet me cramps", "Kamar dard", "Thakan", "Nausea"],
        },
    },
    "anxiety_stress": {
        "kn": {
            "name": "ಒತ್ತಡ / ಆತಂಕ ಸಂಬಂಧಿತ ದೈಹಿಕ ಲಕ್ಷಣಗಳು",
            "reasoning": "ವೇಗದ ಎದೆ ಬಡಿತ, ಬೆವರು ಮತ್ತು ತಲೆಸುತ್ತು ಒತ್ತಡ ಅಥವಾ ಆತಂಕದ ಸಮಯದಲ್ಲಿ ಕಾಣಿಸಿಕೊಳ್ಳಬಹುದು; ವೈದ್ಯಕೀಯ ಕಾರಣಗಳನ್ನೂ ಪರಿಶೀಲಿಸಬೇಕು.",
            "associated": ["ವೇಗದ ಎದೆ ಬಡಿತ", "ಅಶಾಂತಿ", "ಬೆವರು", "ತಲೆಸುತ್ತು", "ಸ್ನಾಯು ಬಿಗಿತ"],
        },
        "hi": {
            "name": "तनाव / चिंता से जुड़े शारीरिक लक्षण",
            "reasoning": "तेज धड़कन, पसीना और चक्कर अधिक तनाव या चिंता में हो सकते हैं, हालांकि चिकित्सकीय कारण भी जांचने चाहिए।",
            "associated": ["तेज धड़कन", "बेचैनी", "पसीना", "चक्कर आना", "मांसपेशियों में तनाव"],
        },
        "hinglish": {
            "name": "Stress / Anxiety-Related Physical Symptoms",
            "reasoning": "Tez dhadkan, pasina aur chakkar stress ya anxiety me ho sakte hain, par medical causes bhi check karwana chahiye.",
            "associated": ["Tez dhadkan", "Bechaini", "Pasina", "Chakkar", "Muscle tension"],
        },
    },
}


def localize_condition(cond_id: str, base_cond: Dict[str, Any], matched_ids: List[str], lang: str) -> Dict[str, Any]:
    l = normalize_lang(lang)
    matched_labels = [get_symptom_label(m, m.replace("_", " ").title(), l) for m in matched_ids]
    if l == "en" or cond_id not in CONDITION_TRANSLATIONS or l not in CONDITION_TRANSLATIONS[cond_id]:
        return {
            "name": base_cond["name"],
            "likelihood": localize_likelihood(base_cond["likelihood"], l),
            "reasoning": base_cond["reasoning"],
            "associated_symptoms": base_cond["associated_symptoms"],
            "matched_symptoms": matched_labels,
        }
    tr = CONDITION_TRANSLATIONS[cond_id][l]
    return {
        "name": tr["name"],
        "likelihood": localize_likelihood(base_cond["likelihood"], l),
        "reasoning": tr["reasoning"],
        "associated_symptoms": tr["associated"],
        "matched_symptoms": matched_labels,
    }


# ---------------------------------------------------------------------------
# 5. Severity Assessments & Emergency Messages
# ---------------------------------------------------------------------------
SEVERITY_COPY: Dict[str, Dict[str, Dict[str, Any]]] = {
    "Low": {
        "en": {
            "explanation": "Symptoms currently appear mild without major warning signs. Supportive home care and monitoring are generally reasonable, with a doctor visit if symptoms worsen.",
            "actions": [
                "Rest well and maintain steady hydration.",
                "Monitor symptoms over the next 24–48 hours.",
                "Consult a doctor if fever rises, pain intensifies, or new warning signs appear.",
            ],
        },
        "kn": {
            "explanation": "ಪ್ರಸ್ತುತ ರೋಗಲಕ್ಷಣಗಳು ಸೌಮ್ಯವಾಗಿದ್ದು ಯಾವುದೇ ಗಂಭೀರ ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳಿಲ್ಲ. ವಿಶ್ರಾಂತಿ ಮತ್ತು ನಿಗಾ ವಹಿಸುವುದು ಸೂಕ್ತ; ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಾದರೆ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ.",
            "actions": [
                "ಚೆನ್ನಾಗಿ ವಿಶ್ರಾಂತಿ ಪಡೆಯಿರಿ ಮತ್ತು ಸಾಕಷ್ಟು ನೀರು ಕುಡಿಯಿರಿ.",
                "ಮುಂದಿನ 24–48 ಗಂಟೆಗಳ ಕಾಲ ಲಕ್ಷಣಗಳನ್ನು ಗಮನಿಸಿ.",
                "ಜ್ವರ ಹೆಚ್ಚಾದರೆ, ನೋವು ತೀವ್ರವಾದರೆ ಅಥವಾ ಹೊಸ ಚಿಹ್ನೆಗಳು ಕಾಣಿಸಿಕೊಂಡರೆ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
            ],
        },
        "hi": {
            "explanation": "अभी लक्षण हल्के प्रतीत होते हैं और कोई गंभीर चेतावनी संकेत नहीं है। आराम और निगरानी उचित है; यदि लक्षण बढ़ें तो डॉक्टर से मिलें।",
            "actions": [
                "अच्छा आराम करें और पर्याप्त पानी पिएं।",
                "अगले 24–48 घंटों तक लक्षणों पर नजर रखें।",
                "यदि बुखार बढ़े, दर्द तेज हो या नए गंभीर लक्षण दिखें तो डॉक्टर से सलाह लें।",
            ],
        },
        "hinglish": {
            "explanation": "Abhi symptoms mild lag rahe hain aur koi major warning sign nahi hai. Aaram aur monitoring theek rahegi; agar symptoms badhein toh doctor se milein.",
            "actions": [
                "Achhe se aaram karein aur paani peete rahein.",
                "Agle 24–48 ghante symptoms monitor karein.",
                "Agar bukhar badhe, dard tez ho ya naye warning signs dikhein toh doctor ko dikhayein.",
            ],
        },
    },
    "Moderate": {
        "en": {
            "explanation": "Your symptom combination or duration warrants attentive monitoring and a timely outpatient consultation if symptoms persist or interfere with daily activities.",
            "actions": [
                "Schedule a medical review within 24–48 hours if symptoms do not begin improving.",
                "Stay hydrated and avoid strenuous exertion.",
                "Seek urgent care immediately if shortness of breath, chest pain, confusion, or high persistent fever develops.",
            ],
        },
        "kn": {
            "explanation": "ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳ ಸಂಯೋಜನೆ ಅಥವಾ ಅವಧಿಗೆ ಎಚ್ಚರಿಕೆಯ ನಿಗಾ ಅಗತ್ಯವಿದೆ. ಲಕ್ಷಣಗಳು ಮುಂದುವರಿದರೆ ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
            "actions": [
                "ಲಕ್ಷಣಗಳು ಸುಧಾರಿಸದಿದ್ದರೆ 24–48 ಗಂಟೆಗಳ ಒಳಗೆ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ.",
                "ದೇಹದಲ್ಲಿ ನೀರಿನ ಅಂಶ ಕಾಪಾಡಿಕೊಳ್ಳಿ ಮತ್ತು ಕಠಿಣ ಶ್ರಮ ತಪ್ಪಿಸಿ.",
                "ಉಸಿರಾಟದ ತೊಂದರೆ, ಎದೆ ನೋವು, ಗೊಂದಲ ಅಥವಾ ಹೆಚ್ಚಿನ ಜ್ವರ ಬಂದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ.",
            ],
        },
        "hi": {
            "explanation": "आपके लक्षणों के संयोजन या अवधि के कारण ध्यानपूर्वक निगरानी और समय पर डॉक्टर से परामर्श की सलाह दी जाती है।",
            "actions": [
                "यदि लक्षणों में सुधार न हो तो 24–48 घंटों के भीतर डॉक्टर को दिखाएं।",
                "पर्याप्त तरल पदार्थ लें और भारी शारीरिक श्रम से बचें।",
                "यदि सांस फूलना, सीने में दर्द, भ्रम या तेज लगातार बुखार हो तो तुरंत आपातकालीन मदद लें।",
            ],
        },
        "hinglish": {
            "explanation": "Aapke symptoms ke combination ya duration ko dekhte hue dhyan se monitor karna aur timely doctor consultation zaroori hai.",
            "actions": [
                "Agar symptoms improve na hon toh 24–48 ghante ke andar doctor se milein.",
                "Hydrated rahein aur heavy exertion avoid karein.",
                "Agar saans phoolna, seene me dard, confusion ya tez bukhar ho toh turant urgent care lein.",
            ],
        },
    },
    "High": {
        "en": {
            "explanation": "One or more reported symptoms or their severity suggest elevated urgency. Same-day medical evaluation by a physician is strongly recommended.",
            "actions": [
                "Arrange a prompt same-day doctor visit or urgent care evaluation.",
                "Avoid self-medicating without clinical advice.",
                "If symptoms suddenly worsen (breathing difficulty, chest pressure, fainting), treat as an emergency immediately.",
            ],
        },
        "kn": {
            "explanation": "ನೀವು ತಿಳಿಸಿದ ಒಂದು ಅಥವಾ ಹೆಚ್ಚಿನ ಲಕ್ಷಣಗಳು ಹೆಚ್ಚಿನ ತುರ್ತುಸ್ಥಿತಿಯನ್ನು ಸೂಚಿಸುತ್ತವೆ. ಇಂದೇ ವೈದ್ಯರ ತಪಾಸಣೆ ಮಾಡಿಸಿಕೊಳ್ಳುವುದು ಅತ್ಯಂತ ಸೂಕ್ತ.",
            "actions": [
                "ಇಂದೇ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ ಅಥವಾ ತುರ್ತು ಚಿಕಿತ್ಸಾ ಕೇಂದ್ರಕ್ಕೆ ಹೋಗಿ.",
                "ವೈದ್ಯರ ಸಲಹೆಯಿಲ್ಲದೆ ಸ್ವಯಂ ಔಷಧಿ ತೆಗೆದುಕೊಳ್ಳಬೇಡಿ.",
                "ಉಸಿರಾಟದ ತೊಂದರೆ, ಎದೆ ಒತ್ತಡ ಅಥವಾ ಮೂರ್ಛೆ ಬಂದರೆ ತಕ್ಷಣ ತುರ್ತು ಸೇವೆ ಪಡೆಯಿರಿ.",
            ],
        },
        "hi": {
            "explanation": "आपके बताए गए एक या अधिक लक्षण अधिक गंभीरता दर्शाते हैं। आज ही डॉक्टर द्वारा चिकित्सकीय जांच की जोरदार सलाह दी जाती है।",
            "actions": [
                "आज ही डॉक्टर से मिलें या नजदीकी क्लिनिक/अस्पताल में जांच कराएं।",
                "बिना चिकित्सकीय सलाह के खुद से दवा न लें।",
                "यदि सांस लेने में तकलीफ, सीने में दबाव या बेहोशी हो तो इसे तुरंत आपातकाल मानें।",
            ],
        },
        "hinglish": {
            "explanation": "Aapke symptoms ki severity high urgency dikha rahi hai. Aaj hi doctor se checkup karwana strongly recommended hai.",
            "actions": [
                "Aaj hi same-day doctor visit ya urgent care checkup karwayein.",
                "Doctor ki salah ke bina self-medication na karein.",
                "Agar symptoms achanak badhein (saans me dikkat, chest pressure, behoshi) toh turant emergency care lein.",
            ],
        },
    },
    "Emergency": {
        "en": {
            "explanation": "Potential life-threatening emergency warning signs detected. Immediate in-person emergency care is required.",
            "actions": [
                "Call local emergency medical services (108 / 112 / 911) immediately.",
                "Go to the nearest hospital Emergency Department with someone's assistance.",
                "Do not delay seeking emergency care for online follow-ups or specialist booking.",
            ],
        },
        "kn": {
            "explanation": "ಜೀವಕ್ಕೆ ಅಪಾಯಕಾರಿಯಾಗಬಹುದಾದ ತುರ್ತು ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು ಕಂಡುಬಂದಿವೆ. ತಕ್ಷಣವೇ ನೇರ ತುರ್ತು ವೈದ್ಯಕೀಯ ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿದೆ.",
            "actions": [
                "ತಕ್ಷಣ ಸ್ಥಳೀಯ ತುರ್ತು ವೈದ್ಯಕೀಯ ಸೇವೆಗೆ (108 / 112 / 911) ಕರೆ ಮಾಡಿ.",
                "ಬೇರೊಬ್ಬರ ಸಹಾಯದಿಂದ ಹತ್ತಿರದ ಆಸ್ಪತ್ರೆಯ ತುರ್ತು ವಿಭಾಗಕ್ಕೆ (Emergency) ಹೋಗಿ.",
                "ಆನ್‌ಲೈನ್ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ತಜ್ಞರ ಅಪಾಯಿಂಟ್‌ಮೆಂಟ್‌ಗಾಗಿ ತುರ್ತು ಚಿಕಿತ್ಸೆಯನ್ನು ವಿಳಂಬ ಮಾಡಬೇಡಿ.",
            ],
        },
        "hi": {
            "explanation": "संभावित रूप से जानलेवा आपातकालीन चेतावनी के संकेत मिले हैं। तुरंत प्रत्यक्ष आपातकालीन चिकित्सा सहायता आवश्यक है।",
            "actions": [
                "तुरंत स्थानीय आपातकालीन चिकित्सा सेवा (108 / 112 / 911) पर कॉल करें।",
                "किसी की सहायता से नजदीकी अस्पताल के इमरजेंसी विभाग में जाएं।",
                "ऑनलाइन जांच या विशेषज्ञ की अपॉइंटमेंट के लिए आपातकालीन देखभाल में देरी न करें।",
            ],
        },
        "hinglish": {
            "explanation": "Potential emergency warning signs detect hue hain. Turant hospital emergency medical care zaroori hai.",
            "actions": [
                "Turant local emergency services (108 / 112 / 911) par call karein.",
                "Kisi ki madad se najdeeki hospital ke Emergency Department jayein.",
                "Online follow-ups ya specialist booking ke liye emergency care bilkul delay na karein.",
            ],
        },
    },
}


def get_severity_copy(level: str, lang: str, emergency_reason: str = "") -> Dict[str, Any]:
    l = normalize_lang(lang)
    entry = SEVERITY_COPY.get(level, SEVERITY_COPY["Low"]).get(l, SEVERITY_COPY.get(level, SEVERITY_COPY["Low"])["en"])
    explanation = entry["explanation"]
    if level == "Emergency" and l == "en" and emergency_reason:
        explanation = f"{emergency_reason} {explanation}"
    return {"explanation": explanation, "immediate_actions": entry["actions"]}


# ---------------------------------------------------------------------------
# 6. Doctor Consultation Recommendation Localization
# ---------------------------------------------------------------------------
SPECIALTY_LABELS = {
    "General Physician": {
        "en": "General Physician",
        "kn": "ಸಾಮಾನ್ಯ ವೈದ್ಯರು (General Physician)",
        "hi": "सामान्य चिकित्सक (General Physician)",
        "hinglish": "General Physician",
    },
    "Cardiologist": {
        "en": "Cardiologist",
        "kn": "ಹೃದ್ರೋಗ ತಜ್ಞರು (Cardiologist)",
        "hi": "हृदय रोग विशेषज्ञ (Cardiologist)",
        "hinglish": "Cardiologist (Heart Specialist)",
    },
    "Dermatologist": {
        "en": "Dermatologist",
        "kn": "ಚರ್ಮರೋಗ ತಜ್ಞರು (Dermatologist)",
        "hi": "त्वचा रोग विशेषज्ञ (Dermatologist)",
        "hinglish": "Dermatologist (Skin Specialist)",
    },
    "Neurologist": {
        "en": "Neurologist",
        "kn": "ನರರೋಗ ತಜ್ಞರು (Neurologist)",
        "hi": "न्यूरोलॉजिस्ट (मस्तिष्क व नस विशेषज्ञ)",
        "hinglish": "Neurologist",
    },
    "Gastroenterologist": {
        "en": "Gastroenterologist",
        "kn": "ಜೀರ್ಣಾಂಗ ತಜ್ಞರು (Gastroenterologist)",
        "hi": "गैस्ट्रोएंटेरोलॉजिस्ट (पेट रोग विशेषज्ञ)",
        "hinglish": "Gastroenterologist (Pet Specialist)",
    },
    "Gynecologist": {
        "en": "Gynecologist",
        "kn": "ಸ್ತ್ರೀರೋಗ ತಜ್ಞರು (Gynecologist)",
        "hi": "स्त्री रोग विशेषज्ञ (Gynecologist)",
        "hinglish": "Gynecologist",
    },
    "Emergency Medicine / Nearest ER": {
        "en": "Emergency Medicine / Nearest ER",
        "kn": "ತುರ್ತು ಚಿಕಿತ್ಸಾ ವಿಭಾಗ (Nearest ER)",
        "hi": "आपातकालीन चिकित्सा / नजदीकी इमरजेंसी (ER)",
        "hinglish": "Emergency Medicine / Najdeeki ER",
    },
}

URGENCY_LABELS = {
    "Low": {
        "en": "Routine / Optional (within a few days if symptoms persist)",
        "kn": "ಸಾಮಾನ್ಯ / ಐಚ್ಛಿಕ (ಲಕ್ಷಣಗಳು ಮುಂದುವರಿದರೆ ಕೆಲವು ದಿನಗಳಲ್ಲಿ)",
        "hi": "सामान्य / वैकल्पिक (यदि लक्षण कुछ दिनों तक बने रहें)",
        "hinglish": "Routine / Optional (agar symptoms kuch din tak rahein)",
    },
    "Moderate": {
        "en": "Soon (within 24–48 hours)",
        "kn": "ಶೀಘ್ರದಲ್ಲೇ (24–48 ಗಂಟೆಗಳ ಒಳಗೆ)",
        "hi": "शीघ्र (24–48 घंटों के भीतर)",
        "hinglish": "Jald (24–48 ghante ke andar)",
    },
    "High": {
        "en": "Prompt / Same-day medical evaluation",
        "kn": "ತಕ್ಷಣ / ಇಂದೇ ವೈದ್ಯಕೀಯ ತಪಾಸಣೆ",
        "hi": "तत्काल / आज ही चिकित्सकीय जांच",
        "hinglish": "Prompt / Aaj hi doctor checkup",
    },
    "Emergency": {
        "en": "Immediate Emergency Care (Right Now)",
        "kn": "ತಕ್ಷಣದ ತುರ್ತು ಚಿಕಿತ್ಸೆ (ಈಗಲೇ)",
        "hi": "तुरंत आपातकालीन देखभाल (अभी)",
        "hinglish": "Turant Emergency Care (Abhi)",
    },
}

DOCTOR_REASON_COPY = {
    "emergency": {
        "en": "Emergency warning signs override routine specialist referrals. Go to the nearest Emergency Room or call emergency services immediately.",
        "kn": "ತುರ್ತು ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು ಸಾಮಾನ್ಯ ತಜ್ಞರ ಭೇಟಿಗಿಂತ ಹೆಚ್ಚಿನ ಆದ್ಯತೆ ಹೊಂದಿವೆ. ತಕ್ಷಣ ಹತ್ತಿರದ ತುರ್ತು ವಿಭಾಗಕ್ಕೆ ಹೋಗಿ ಅಥವಾ 108/112 ಗೆ ಕರೆ ಮಾಡಿ.",
        "hi": "आपातकालीन संकेत सामान्य विशेषज्ञ परामर्श से अधिक महत्वपूर्ण हैं। तुरंत नजदीकी इमरजेंसी में जाएं या 108/112 पर कॉल करें।",
        "hinglish": "Emergency warning signs sabse pehle priority hain. Specialist dhoondhne mein delay na karein—turant ER jayein ya 108/112 par call karein.",
    },
    "Cardiologist": {
        "en": "Cardiovascular evaluation helps safely assess chest discomfort or palpitations.",
        "kn": "ಎದೆ ನೋವು ಅಥವಾ ವೇಗದ ಎದೆ ಬಡಿತವನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಪರೀಕ್ಷಿಸಲು ಹೃದ್ರೋಗ ತಪಾಸಣೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ.",
        "hi": "सीने में दर्द या तेज धड़कन की सुरक्षित जांच के लिए हृदय विशेषज्ञ का मूल्यांकन आवश्यक है।",
        "hinglish": "Seene me dard ya tez dhadkan ko safely check karne ke liye heart evaluation zaroori hai.",
    },
    "Dermatologist": {
        "en": "A dermatologist can visually evaluate skin rashes, allergies, or dermatitis accurately.",
        "kn": "ಚರ್ಮದ ದದ್ದು, ಅಲರ್ಜಿ ಅಥವಾ ತುರಿಕೆಯನ್ನು ಚರ್ಮರೋಗ ತಜ್ಞರು ನಿಖರವಾಗಿ ಪರಿಶೀಲಿಸಬಹುದು.",
        "hi": "त्वचा विशेषज्ञ चकत्ते, खुजली या एलर्जी की सटीक जांच कर सकते हैं।",
        "hinglish": "Dermatologist skin rash, khujli ya allergy ko accurately check kar sakte hain.",
    },
    "Gynecologist": {
        "en": "A gynecologist can evaluate pelvic or menstrual-related pain and rule out reproductive causes.",
        "kn": "ಕೆಳ ಹೊಟ್ಟೆ ಅಥವಾ ಋತುಚಕ್ರ ಸಂಬಂಧಿತ ನೋವನ್ನು ಸ್ತ್ರೀರೋಗ ತಜ್ಞರು ಸರಿಯಾಗಿ ಮೌಲ್ಯಮಾಪನ ಮಾಡಬಹುದು.",
        "hi": "स्त्री रोग विशेषज्ञ निचले पेट या पीरियड्स से जुड़े दर्द की सही जांच कर सकते हैं।",
        "hinglish": "Gynecologist pelvic ya period-related pain ko achhe se evaluate kar sakte hain.",
    },
    "Gastroenterologist": {
        "en": "Digestive symptoms can be thoroughly assessed for gastritis, reflux, or gastrointestinal infection.",
        "kn": "ಹೊಟ್ಟೆ ನೋವು, ಆಮ್ಲೀಯತೆ ಅಥವಾ ಜೀರ್ಣಾಂಗದ ಸೋಂಕನ್ನು ಜೀರ್ಣಾಂಗ ತಜ್ಞರು ಸಮಗ್ರವಾಗಿ ಪರೀಕ್ಷಿಸಬಹುದು.",
        "hi": "पाचन संबंधी लक्षणों (गैस्ट्राइटिस, एसिडिटी या पेट के संक्रमण) की विस्तृत जांच के लिए यह विशेषज्ञ उपयुक्त हैं।",
        "hinglish": "Pet ke symptoms (gastritis, acidity ya infection) ke proper checkup ke liye yeh specialist best hain.",
    },
    "Neurologist": {
        "en": "A neurologist specializes in recurring migraines, persistent vertigo, and complex headache patterns.",
        "kn": "ಮೈಗ್ರೇನ್, ನಿರಂತರ ತಲೆಸುತ್ತು ಮತ್ತು ಸಂಕೀರ್ಣ ತಲೆನೋವಿಗೆ ನರರೋಗ ತಜ್ಞರು ಸೂಕ್ತ ಚಿಕಿತ್ಸೆ ನೀಡುತ್ತಾರೆ.",
        "hi": "बार-बार होने वाले माइग्रेन, लगातार चक्कर और गंभीर सिरदर्द के लिए न्यूरोलॉजिस्ट विशेषज्ञ होते हैं।",
        "hinglish": "Migraine, lagatar chakkar aur complex headache ke liye Neurologist specialist hote hain.",
    },
    "General Physician": {
        "en": "A General Physician provides a comprehensive initial evaluation and guides any diagnostic tests or specialist referral.",
        "kn": "ಸಾಮಾನ್ಯ ವೈದ್ಯರು ಸಮಗ್ರ ಪ್ರಾಥಮಿಕ ತಪಾಸಣೆ ನಡೆಸಿ, ಅಗತ್ಯ ಪರೀಕ್ಷೆಗಳು ಅಥವಾ ತಜ್ಞರ ಸಲಹೆಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತಾರೆ.",
        "hi": "सामान्य चिकित्सक संपूर्ण प्रारंभिक जांच करके आवश्यक टेस्ट या विशेषज्ञ रेफरल का मार्गदर्शन करते हैं।",
        "hinglish": "General Physician complete initial checkup karke zaroori tests ya specialist referral guide karte hain.",
    },
}


def localize_doctor_rec(specialty_key: str, severity_level: str, is_emergency: bool, lang: str) -> Dict[str, Any]:
    l = normalize_lang(lang)
    spec_key = "Emergency Medicine / Nearest ER" if is_emergency else specialty_key
    reason_key = "emergency" if is_emergency else (specialty_key if specialty_key in DOCTOR_REASON_COPY else "General Physician")
    return {
        "specialty": SPECIALTY_LABELS.get(spec_key, {}).get(l, spec_key),
        "urgency": URGENCY_LABELS.get("Emergency" if is_emergency else severity_level, URGENCY_LABELS["Moderate"]).get(l),
        "reason": DOCTOR_REASON_COPY[reason_key].get(l, DOCTOR_REASON_COPY[reason_key]["en"]),
    }


# ---------------------------------------------------------------------------
# 7. Symptom Relationships Localization
# ---------------------------------------------------------------------------
RELATIONSHIP_PAIR_MEANINGS: Dict[frozenset, Dict[str, str]] = {
    frozenset({"headache", "fever"}): {
        "kn": "ತಲೆನೋವು ಮತ್ತು ಜ್ವರ ಒಟ್ಟಿಗೆ ಬರುವುದು ವೈರಲ್/ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕು ಅಥವಾ ನಿರ್ಜಲೀಕರಣವನ್ನು ಸೂಚಿಸಬಹುದು.",
        "hi": "सिरदर्द और बुखार का एक साथ होना अक्सर वायरल या बैक्टीरियल संक्रमण या डिहाइड्रेशन दर्शाता है।",
        "hinglish": "Sir dard aur bukhar ek saath aana aksar viral/bacterial infection ya dehydration dikhata hai.",
    },
    frozenset({"headache", "nausea"}): {
        "kn": "ತಲೆನೋವಿನೊಂದಿಗೆ ವಾಕರಿಕೆ ಬರುವುದು ಮೈಗ್ರೇನ್ ಅಥವಾ ನಿರ್ಜಲೀಕರಣದ ಸಾಮಾನ್ಯ ಲಕ್ಷಣವಾಗಿದೆ.",
        "hi": "सिरदर्द के साथ मतली होना माइग्रेन या डिहाइड्रेशन का सामान्य पैटर्न है।",
        "hinglish": "Sir dard ke saath matli aana migraine ya dehydration ka common pattern hai.",
    },
    frozenset({"cough", "sore_throat"}): {
        "kn": "ಕೆಮ್ಮು ಮತ್ತು ಗಂಟಲು ನೋವು ಒಟ್ಟಿಗೆ ಇರುವುದು ಸಾಮಾನ್ಯವಾಗಿ ಶ್ವಾಸನಾಳದ ಮೇಲ್ಭಾಗದ ವೈರಲ್ ಸೋಂಕನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
        "hi": "खांसी और गले में खराश एक साथ होना ऊपरी श्वसन मार्ग के वायरल संक्रमण की ओर इशारा करता है।",
        "hinglish": "Khansi aur gale me kharash ek saath hona aam taur par viral respiratory infection dikhata hai.",
    },
    frozenset({"cough", "fever"}): {
        "kn": "ಕೆಮ್ಮಿನೊಂದಿಗೆ ಜ್ವರ ಇರುವುದು ಫ್ಲೂ, ಬ್ರಾಂಕೈಟಿಸ್ ಅಥವಾ ಶ್ವಾಸಕೋಶದ ಸೋಂಕಿನ ಸಾಧ್ಯತೆಯನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ.",
        "hi": "खांसी के साथ बुखार होने से फ्लू, ब्रोंकाइटिस या निचले श्वसन संक्रमण की संभावना बढ़ती है।",
        "hinglish": "Khansi ke saath bukhar hone se flu ya bronchitis ki possibility badh jaati hai.",
    },
    frozenset({"stomach_pain", "nausea"}): {
        "kn": "ಹೊಟ್ಟೆ ನೋವು ಮತ್ತು ವಾಕರಿಕೆ ಸಾಮಾನ್ಯವಾಗಿ ಗ್ಯಾಸ್ಟ್ರೈಟಿಸ್, ಆಮ್ಲೀಯತೆ ಅಥವಾ ಹೊಟ್ಟೆಯ ಸೋಂಕಿನಿಂದ ಉಂಟಾಗುತ್ತದೆ.",
        "hi": "पेट दर्द के साथ मतली आमतौर पर गैस्ट्राइटिस, एसिड रिफ्लक्स या पेट के संक्रमण से होती है।",
        "hinglish": "Pet dard aur nausea aksar gastritis, acidity ya stomach infection ki wajah se hota hai.",
    },
    frozenset({"stomach_pain", "diarrhea"}): {
        "kn": "ಹೊಟ್ಟೆ ನೋವು ಮತ್ತು ಭೇದಿ ಒಟ್ಟಿಗೆ ಇರುವುದು ತೀವ್ರ ಜೀರ್ಣಾಂಗದ ಸೋಂಕು ಅಥವಾ ಆಹಾರ ಅಲರ್ಜಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
        "hi": "पेट दर्द और दस्त एक साथ होना तीव्र पाचन संक्रमण या फूड पॉइजनिंग दर्शाता है।",
        "hinglish": "Pet dard ke saath dast aana acute stomach infection ya food poisoning ka sign hota hai.",
    },
    frozenset({"fatigue", "dizziness"}): {
        "kn": "ಆಯಾಸ ಮತ್ತು ತಲೆಸುತ್ತು ಒಟ್ಟಿಗೆ ಇರುವುದು ನಿರ್ಜಲೀಕರಣ, ಕಡಿಮೆ ರಕ್ತದ ಸಕ್ಕರೆ ಅಥವಾ ರಕ್ತಹೀನತೆಗೆ ಸಂಬಂಧಿಸಿರಬಹುದು.",
        "hi": "थकान और चक्कर एक साथ होना डिहाइड्रेशन, लो ब्लड शुगर या एनीमिया से जुड़ा हो सकता है।",
        "hinglish": "Thakan aur chakkar ek saath aana dehydration, low sugar ya anemia se juda ho sakta hai.",
    },
    frozenset({"fever", "body_ache"}): {
        "kn": "ಜ್ವರ ಮತ್ತು ಮೈಕೈ ನೋವು ಫ್ಲೂ ಅಥವಾ ಡೆಂಗ್ಯೂ ಮಾದರಿಯ ವೈರಲ್ ಜ್ವರದ ಪ್ರಮುಖ ಲಕ್ಷಣಗಳಾಗಿವೆ.",
        "hi": "बुखार और बदन दर्द मौसमी फ्लू या डेंगू जैसे वायरल बुखार के प्रमुख लक्षण हैं।",
        "hinglish": "Bukhar aur badan dard seasonal flu ya dengue jaise viral fever ke main lakshan hain.",
    },
    frozenset({"runny_nose", "facial_pressure"}): {
        "kn": "ನೆಗಡಿ ಮತ್ತು ಮುಖದ ಒತ್ತಡ ಒಟ್ಟಿಗೆ ಇರುವುದು ಸೈನಸ್ ಉರಿಯೂತ ಅಥವಾ ಅಲರ್ಜಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ.",
        "hi": "बहती नाक और चेहरे में दबाव एक साथ होना साइनस की सूजन या एलर्जी का संकेत देता है।",
        "hinglish": "Behti naak aur chehre me pressure ek saath hona sinus inflammation ya allergy dikhata hai.",
    },
    frozenset({"chest_pain", "acidity"}): {
        "kn": "ಎದೆ ಉರಿ ಆಮ್ಲೀಯತೆಯಿಂದ ಉಂಟಾಗಬಹುದು, ಆದರೆ ಎದೆ ನೋವನ್ನು ಸುರಕ್ಷತೆಗಾಗಿ ಯಾವಾಗಲೂ ಹೃದಯದ ಅಪಾಯದಿಂದ ಬೇರ್ಪಡಿಸಿ ಪರೀಕ್ಷಿಸಬೇಕು.",
        "hi": "सीने में जलन एसिड रिफ्लक्स से हो सकती है, लेकिन सुरक्षा के लिए किसी भी सीने के दर्द में हृदय संबंधी कारणों की जांच आवश्यक है।",
        "hinglish": "Seene me jalan acidity se ho sakti hai, lekin safety ke liye chest pain me cardiac causes rule out karna zaroori hai.",
    },
    frozenset({"burning_urination", "fever"}): {
        "kn": "ಮೂತ್ರ ಮಾಡುವಾಗ ಉರಿಯೊಂದಿಗೆ ಜ್ವರ ಇದ್ದರೆ ಮೂತ್ರನಾಳದ ಸೋಂಕು ಕಿಡ್ನಿಗೆ ಹರಡಿರಬಹುದು—ತ್ವರಿತ ವೈದ್ಯಕೀಯ ತಪಾಸಣೆ ಅಗತ್ಯ.",
        "hi": "पेशाब में जलन के साथ बुखार होने पर संक्रमण गुर्दे तक फैलने की आशंका हो सकती है—तुरंत डॉक्टर को दिखाएं।",
        "hinglish": "Peshab me jalan ke saath bukhar hone par UTI upar kidney tak badh sakta hai—jaldi medical checkup zaroori hai.",
    },
}

RELATIONSHIP_TEMPLATES = {
    "multi_summary": {
        "en": "Your combination of {names} helps narrow possibilities more effectively than any single symptom alone.",
        "kn": "{names} ಇವುಗಳ ಸಂಯೋಜನೆಯು ಒಂದೇ ಲಕ್ಷಣಕ್ಕಿಂತ ಹೆಚ್ಚು ನಿಖರವಾಗಿ ಸಾಧ್ಯತೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.",
        "hi": "{names} का एक साथ होना किसी एक लक्षण की तुलना में संभावित कारणों को बेहतर ढंग से समझने में मदद करता है।",
        "hinglish": "{names} ka combination kisi ek symptom ke muqable zyada achhe se possibilities samajhne mein madad karta hai.",
    },
    "single_summary": {
        "en": "Analyzing {name} on its own—checking whether related symptoms appear will improve accuracy.",
        "kn": "{name} ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ವಿಶ್ಲೇಷಿಸಲಾಗುತ್ತಿದೆ—ಸಂಬಂಧಿತ ಇತರ ಲಕ್ಷಣಗಳನ್ನು ತಿಳಿಸಿದರೆ ನಿಖರತೆ ಹೆಚ್ಚುತ್ತದೆ.",
        "hi": "{name} का अकेले विश्लेषण किया जा रहा है—यदि कोई अन्य संबंधित लक्षण हो तो बताने से आकलन बेहतर होगा।",
        "hinglish": "{name} ko akele analyze kiya ja raha hai—koi aur related symptom ho toh batane se accuracy badhegi.",
    },
    "multi_impact": {
        "en": "Co-occurring symptoms across body systems help separate localized issues from systemic illnesses like flu or dehydration.",
        "kn": "ಒಟ್ಟಿಗೆ ಕಾಣಿಸಿಕೊಳ್ಳುವ ಲಕ್ಷಣಗಳು ಸ್ಥಳೀಯ ಸಮಸ್ಯೆಗಳನ್ನು ಫ್ಲೂ ಅಥವಾ ನಿರ್ಜಲೀಕರಣದಂತಹ ಸಮಗ್ರ ಸಮಸ್ಯೆಗಳಿಂದ ಬೇರ್ಪಡಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ.",
        "hi": "एक साथ होने वाले लक्षण स्थानीय समस्याओं और फ्लू या डिहाइड्रेशन जैसी शारीरिक स्थितियों में अंतर समझने में मदद करते हैं।",
        "hinglish": "Saath mein aane wale symptoms local issues aur flu/dehydration jaise systemic issues mein farq samajhne mein help karte hain.",
    },
    "single_impact": {
        "en": "Adding duration, severity, and any accompanying symptoms significantly sharpens the assessment.",
        "kn": "ಲಕ್ಷಣಗಳ ಅವಧಿ, ತೀವ್ರತೆ ಮತ್ತು ಇತರ ಲಕ್ಷಣಗಳನ್ನು ಸೇರಿಸುವುದರಿಂದ ಮೌಲ್ಯಮಾಪನ ಇನ್ನಷ್ಟು ನಿಖರವಾಗುತ್ತದೆ.",
        "hi": "अवधि, गंभीरता और साथ के लक्षण जोड़ने से यह आकलन काफी अधिक सटीक हो जाता है।",
        "hinglish": "Duration, severity aur koi aur symptom add karne se assessment aur accurate ho jata hai.",
    },
    "fallback_meaning": {
        "en": "{primary} is evaluated alongside timing, intensity, and any accompanying symptoms to narrow possible causes.",
        "kn": "ಸಂಭಾವ್ಯ ಕಾರಣಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು {primary} ಅನ್ನು ಸಮಯ, ತೀವ್ರತೆ ಮತ್ತು ಇತರ ಲಕ್ಷಣಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ.",
        "hi": "संभावित कारणों को समझने के लिए {primary} का मूल्यांकन समय, तीव्रता और अन्य लक्षणों के साथ किया जाता है।",
        "hinglish": "Possible causes samajhne ke liye {primary} ko timing, intensity aur dusre symptoms ke saath evaluate kiya jata hai.",
    },
}


# ---------------------------------------------------------------------------
# 8. Personal Health Profile Considerations Localization
# ---------------------------------------------------------------------------
PROFILE_NOTE_TEMPLATES = {
    "age_senior": {
        "en": "Health Profile (Age {age}): Older adults should seek earlier clinical review for fever, dizziness, or respiratory symptoms.",
        "kn": "ಆರೋಗ್ಯ ಪ್ರೊಫೈಲ್ (ವಯಸ್ಸು {age}): ಹಿರಿಯ ನಾಗರಿಕರು ಜ್ವರ, ತಲೆಸುತ್ತು ಅಥವಾ ಉಸಿರಾಟದ ಲಕ್ಷಣಗಳಿಗೆ ಬೇಗನೆ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಬೇಕು.",
        "hi": "स्वास्थ्य प्रोफ़ाइल (आयु {age}): वरिष्ठ नागरिकों को बुखार, चक्कर या श्वसन लक्षणों पर जल्दी डॉक्टर को दिखाना चाहिए।",
        "hinglish": "Health Profile (Age {age}): Older adults ko bukhar, chakkar ya breathing symptoms ke liye jaldi doctor se milna chahiye.",
    },
    "age_child": {
        "en": "Health Profile (Age {age}): Pediatric symptoms can change quickly—please review with a pediatrician.",
        "kn": "ಆರೋಗ್ಯ ಪ್ರೊಫೈಲ್ (ವಯಸ್ಸು {age}): ಮಕ್ಕಳಲ್ಲಿ ರೋಗಲಕ್ಷಣಗಳು ಬೇಗನೆ ಬದಲಾಗಬಹುದು—ದಯವಿಟ್ಟು ಮಕ್ಕಳ ತಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "hi": "स्वास्थ्य प्रोफ़ाइल (आयु {age}): बच्चों में लक्षण तेजी से बदल सकते हैं—कृपया बाल रोग विशेषज्ञ से परामर्श लें।",
        "hinglish": "Health Profile (Age {age}): Bachchon me symptoms jaldi badal sakte hain—please pediatrician se consult karein.",
    },
    "conditions": {
        "en": "Noted existing condition(s): {items}. Mention these when consulting your doctor.",
        "kn": "ದಾಖಲಾದ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಕಾಯಿಲೆ(ಗಳು): {items}. ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡುವಾಗ ಇವುಗಳನ್ನು ತಿಳಿಸಿ.",
        "hi": "दर्ज मौजूदा स्वास्थ्य स्थितियां: {items}। डॉक्टर से परामर्श के समय इन्हें जरूर बताएं।",
        "hinglish": "Existing condition(s): {items}. Doctor se milte waqt yeh zaroor batayein.",
    },
    "allergies": {
        "en": "Recorded allergy alert: {items}—verify all over-the-counter or prescribed products before use.",
        "kn": "ಅಲರ್ಜಿ ಎಚ್ಚರಿಕೆ: {items}—ಯಾವುದೇ ಔಷಧಿ ಬಳಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.",
        "hi": "एलर्जी चेतावनी: {items}—किसी भी दवा के उपयोग से पहले डॉक्टर/फार्मासिस्ट से जांच लें।",
        "hinglish": "Allergy alert: {items}—koi bhi medicine lene se pehle zaroor verify karein.",
    },
    "medications": {
        "en": "Current medication(s) on profile: {items}. Check for interactions before adding any new remedy.",
        "kn": "ಪ್ರಸ್ತುತ ಔಷಧಿಗಳು: {items}. ಹೊಸ ಔಷಧಿ ತೆಗೆದುಕೊಳ್ಳುವ ಮೊದಲು ಪರಸ್ಪರ ಪರಿಣಾಮಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "hi": "वर्तमान दवाइयां: {items}। कोई भी नया उपचार शुरू करने से पहले दवाइयों के परस्पर प्रभाव की जांच करें।",
        "hinglish": "Current medicines: {items}. Koi bhi nayi medicine lene se pehle interaction check kar lein.",
    },
}


# ---------------------------------------------------------------------------
# 9. Medicine & Disease Localized Disclaimers & Category / Detail Summaries
# ---------------------------------------------------------------------------
MEDICINE_DISCLAIMER = {
    "en": "Educational information only. AI HealthMate does not prescribe medications or recommend dosage adjustments. Always consult a licensed doctor or pharmacist.",
    "kn": "ಇದು ಕೇವಲ ಶೈಕ್ಷಣಿಕ ಮಾಹಿತಿ ಮಾತ್ರ. AI HealthMate ಔಷಧಿಗಳನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ ಅಥವಾ ಪ್ರಮಾಣ ಬದಲಾಯಿಸಲು ಸಲಹೆ ನೀಡುವುದಿಲ್ಲ. ದಯವಿಟ್ಟು ಅರ್ಹ ವೈದ್ಯರು ಅಥವಾ ಔಷಧಿ ತಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
    "hi": "केवल शैक्षिक जानकारी। AI HealthMate दवाइयां प्रिस्क्राइब नहीं करता और न ही डोज़ बदलने की सलाह देता है। कृपया योग्य डॉक्टर या फार्मासिस्ट से परामर्श लें।",
    "hinglish": "Sirf educational information hai. AI HealthMate medicines prescribe nahi karta aur dosage change recommend nahi karta. Kripya doctor ya pharmacist se consult karein.",
}

MEDICINE_CATEGORY_LABELS = {
    "Analgesic & Antipyretic (Pain & Fever Reliever)": {
        "kn": "ನೋವು ಮತ್ತು ಜ್ವರ ನಿವಾರಕ (Analgesic & Antipyretic)",
        "hi": "दर्द और बुखार निवारक (Analgesic & Antipyretic)",
        "hinglish": "Pain & Fever Reliever (Analgesic & Antipyretic)",
    },
    "NSAID (Anti-inflammatory & Pain Reliever)": {
        "kn": "ಉರಿಯೂತ ಮತ್ತು ನೋವು ನಿವಾರಕ (NSAID)",
        "hi": "सूजन और दर्द निवारक (NSAID)",
        "hinglish": "Anti-inflammatory & Pain Reliever (NSAID)",
    },
    "Second-Generation Antihistamine": {
        "kn": "ಅಲರ್ಜಿ ನಿವಾರಕ (Antihistamine)",
        "hi": "एलर्जी रोधी दवा (Antihistamine)",
        "hinglish": "Allergy Medicine (Antihistamine)",
    },
    "Proton Pump Inhibitor (Acid Reducer)": {
        "kn": "ಆಮ್ಲೀಯತೆ ಕಡಿಮೆ ಮಾಡುವ ಔಷಧಿ (PPI)",
        "hi": "एसिडिटी कम करने की दवा (PPI)",
        "hinglish": "Acidity Kam Karne ki Dawa (PPI)",
    },
    "Penicillin-Class Antibiotic (Prescription Only)": {
        "kn": "ಆಂಟಿಬಯೋಟಿಕ್ – ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ (Antibiotic)",
        "hi": "एंटीबायोटिक – केवल डॉक्टर के पर्चे पर (Antibiotic)",
        "hinglish": "Antibiotic (Prescription Only)",
    },
    "Macrolide Antibiotic (Prescription Only)": {
        "kn": "ಆಂಟಿಬಯೋಟಿಕ್ – ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ (Macrolide Antibiotic)",
        "hi": "एंटीबायोटिक – केवल डॉक्टर के पर्चे पर (Macrolide Antibiotic)",
        "hinglish": "Macrolide Antibiotic (Prescription Only)",
    },
    "Oral Antidiabetic (Biguanide – Prescription Only)": {
        "kn": "ಮಧುಮೇಹ ನಿಯಂತ್ರಣ ಔಷಧಿ – ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ",
        "hi": "मधुमेह (डायबिटीज) की दवा – केवल डॉक्टर के पर्चे पर",
        "hinglish": "Diabetes Control Medicine (Prescription Only)",
    },
    "Fluid & Electrolyte Replacement": {
        "kn": "ದ್ರವ ಮತ್ತು ಎಲೆಕ್ಟ್ರೋಲೈಟ್ ಪುನರ್ಭರ್ತಿ (ORS)",
        "hi": "द्रव और इलेक्ट्रोलाइट की पूर्ति (ORS)",
        "hinglish": "Dehydration & Electrolyte Replacement (ORS)",
    },
    "Short-Acting Bronchodilator (Prescription Rescue Inhaler)": {
        "kn": "ಶ್ವಾಸನಾಳ ವಿಸ್ತರಿಸುವ ಇನ್ಹೇಲರ್ – ವೈದ್ಯರ ಸಲಹೆಯಂತೆ",
        "hi": "श्वासनली खोलने वाला इनहेलर – डॉक्टर की सलाह से",
        "hinglish": "Rescue Inhaler (Bronchodilator – Prescription Only)",
    },
    "Vitamin Supplement": {
        "kn": "ವಿಟಮಿನ್ ಪೂರಕ (Vitamin Supplement)",
        "hi": "विटामिन सप्लीमेंट",
        "hinglish": "Vitamin Supplement",
    },
    "NSAID & Antiplatelet Agent": {
        "kn": "ನೋವು ನಿವಾರಕ ಮತ್ತು ರಕ್ತ ತೆಳುಗೊಳಿಸುವ ಔಷಧಿ (NSAID & Antiplatelet)",
        "hi": "दर्द निवारक और एंटीप्लेटलेट दवा (NSAID & Antiplatelet)",
        "hinglish": "NSAID & Antiplatelet Medicine",
    },
    "Leukotriene Receptor Antagonist (Prescription)": {
        "kn": "ಅಸ್ತಮಾ ಮತ್ತು ಅಲರ್ಜಿ ನಿಯಂತ್ರಣ ಔಷಧಿ – ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ",
        "hi": "अस्थमा व एलर्जी नियंत्रण दवा – केवल डॉक्टर के पर्चे पर",
        "hinglish": "Asthma & Allergy Control Medicine (Prescription Only)",
    },
    "Statin (Cholesterol-Lowering Medication – Prescription)": {
        "kn": "ಕೊಲೆಸ್ಟ್ರಾಲ್ ಕಡಿಮೆ ಮಾಡುವ ಔಷಧಿ (Statin – ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ)",
        "hi": "कोलेस्ट्रॉल कम करने की दवा (Statin – केवल डॉक्टर के पर्चे पर)",
        "hinglish": "Cholesterol Kam Karne ki Dawa (Statin – Prescription Only)",
    },
}

MEDICINE_TRANSLATIONS: Dict[str, Dict[str, Dict[str, List[str]]]] = {
    "paracetamol": {
        "kn": {
            "general_uses": ["ಸೌಮ್ಯದಿಂದ ಮಧ್ಯಮ ಜ್ವರವನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.", "ತಲೆನೋವು, ಮೈಕೈ ನೋವು ಮತ್ತು ಸೌಮ್ಯ ನೋವು ನಿವಾರಣೆಗೆ ಬಳಸಲಾಗುತ್ತದೆ."],
            "common_side_effects": ["ಸರಿಯಾದ ಪ್ರಮಾಣದಲ್ಲಿ ಬಳಸಿದಾಗ ಸಾಮಾನ್ಯವಾಗಿ ಸುರಕ್ಷಿತವಾಗಿದೆ.", "ಅಪರೂಪವಾಗಿ ಸೌಮ್ಯ ವಾಕರಿಕೆ ಅಥವಾ ಚರ್ಮದ ಅಲರ್ಜಿ."],
            "precautions": ["ದೈನಂದಿನ ಮಿತಿಯನ್ನು ಮೀರಬೇಡಿ—ಹೆಚ್ಚಿನ ಪ್ರಮಾಣವು ಯಕೃತ್ತಿಗೆ (Liver) ಹಾನಿ ಮಾಡಬಹುದು.", "ಶೀತ/ಫ್ಲೂ ಸಂಯೋಜಿತ ಔಷಧಿಗಳಲ್ಲಿ ಈಗಾಗಲೇ Paracetamol ಇದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ."],
            "important_interactions": ["ಮದ್ಯಪಾನವು ಯಕೃತ್ತಿನ ಮೇಲೆ ಒತ್ತಡ ಹೆಚ್ಚಿಸುತ್ತದೆ.", "Warfarin ನಂತಹ ರಕ್ತ ತೆಳುಗೊಳಿಸುವ ಔಷಧಿಗಳು (ನಿಯಮಿತ ಬಳಕೆಯಲ್ಲಿ)."],
            "when_to_consult_doctor": ["ಜ್ವರ 3 ದಿನಕ್ಕಿಂತ ಹೆಚ್ಚು ಮುಂದುವರಿದರೆ.", "ಕಣ್ಣು/ಚರ್ಮ ಹಳದಿಯಾದರೆ ಅಥವಾ ಯಕೃತ್ತಿನ ಕಾಯಿಲೆ ಇದ್ದರೆ."],
        },
        "hi": {
            "general_uses": ["हल्के से मध्यम बुखार को कम करने में मदद करती है।", "सिरदर्द, बदन दर्द और हल्के दर्द से राहत के लिए उपयोग की जाती है।"],
            "common_side_effects": ["निर्धारित सीमा में उपयोग करने पर सामान्यतः सुरक्षित है।", "कभी-कभी हल्की मतली या दुर्लभ त्वचा एलर्जी।"],
            "precautions": ["दैनिक अधिकतम सीमा से अधिक न लें—अधिक मात्रा से लिवर को गंभीर नुकसान हो सकता है।", "कोल्ड/फ्लू की अन्य दवाइयों में पहले से Paracetamol तो नहीं है, जांच लें।"],
            "important_interactions": ["अधिक शराब के सेवन से लिवर पर दबाव बढ़ता है।", "Warfarin जैसी खून पतला करने वाली दवाइयां (नियमित उपयोग में)।"],
            "when_to_consult_doctor": ["यदि बुखार 3 दिन से अधिक रहे या बहुत तेज हो।", "यदि पीलिया, गहरा पेशाब या लिवर की बीमारी हो।"],
        },
        "hinglish": {
            "general_uses": ["Mild se moderate bukhar kam karne mein madad karti hai.", "Sir dard, badan dard aur halke dard se aaram deti hai."],
            "common_side_effects": ["Sahi limit mein lene par aam taur par well-tolerated hai.", "Kabhi-kabhi halki matli ya rare skin rash."],
            "precautions": ["Labeled daily limit cross na karein—zyada dose liver ko nuksan pahuncha sakti hai.", "Combination cold/flu medicines check karein taki double dose na ho."],
            "important_interactions": ["Heavy alcohol lene se liver risk badhta hai.", "Warfarin jaisi blood thinners (regular use mein)."],
            "when_to_consult_doctor": ["Agar bukhar 3 din se zyada rahe.", "Agar aankhon/skin me peelaapan ya liver problem ho."],
        },
    },
    "ibuprofen": {
        "kn": {
            "general_uses": ["ಉರಿಯೂತ, ಕೀಲು/ಮೈಕೈ ನೋವು, ತಲೆನೋವು ಮತ್ತು ಋತುಚಕ್ರದ ನೋವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ.", "ಜ್ವರ ಕಡಿಮೆ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ."],
            "common_side_effects": ["ಹೊಟ್ಟೆ ಉರಿ, ಆಮ್ಲೀಯತೆ ಅಥವಾ ಅಜೀರ್ಣ.", "ಸೌಮ್ಯ ವಾಕರಿಕೆ ಅಥವಾ ತಲೆಸುತ್ತು."],
            "precautions": ["ಹೊಟ್ಟೆ ಉರಿ ತಪ್ಪಿಸಲು ಸಾಮಾನ್ಯವಾಗಿ ಊಟದ ನಂತರ ತೆಗೆದುಕೊಳ್ಳಲಾಗುತ್ತದೆ.", "ಹೊಟ್ಟೆ ಹುಣ್ಣು, ಕಿಡ್ನಿ ಸಮಸ್ಯೆ, ಅಸ್ತಮಾ ಅಥವಾ ಅಧಿಕ ರಕ್ತದೊತ್ತಡ ಇದ್ದರೆ ವೈದ್ಯರ ಸಲಹೆ ಪಡೆಯಿರಿ."],
            "important_interactions": ["ರಕ್ತ ತೆಳುಗೊಳಿಸುವ ಔಷಧಿಗಳು (Warfarin, Aspirin)—ರಕ್ತಸ್ರಾವದ ಅಪಾಯ ಹೆಚ್ಚುತ್ತದೆ.", "ಇತರ NSAID ಗಳೊಂದಿಗೆ (Diclofenac, Naproxen) ಸೇರಿಸಬೇಡಿ."],
            "when_to_consult_doctor": ["ಕಪ್ಪು ಮಲ, ತೀವ್ರ ಹೊಟ್ಟೆ ನೋವು ಅಥವಾ ಉಸಿರಾಟದ ತೊಂದರೆ ಕಾಣಿಸಿಕೊಂಡರೆ."],
        },
        "hi": {
            "general_uses": ["सूजन, जोड़ों/मांसपेशियों के दर्द, सिरदर्द और पीरियड्स के दर्द को कम करती है।", "बुखार कम करने में सहायक है।"],
            "common_side_effects": ["पेट में जलन, एसिडिटी या अपच।", "हल्की मतली या चक्कर।"],
            "precautions": ["पेट की जलन से बचने के लिए अक्सर भोजन के साथ ली जाती है।", "पेट के अल्सर, किडनी रोग, अस्थमा या हाई बीपी में डॉक्टर से सलाह लें।"],
            "important_interactions": ["खून पतला करने वाली दवाइयां (Warfarin, Aspirin)—ब्लीडिंग का खतरा बढ़ता है।", "अन्य NSAIDs के साथ न मिलाएं।"],
            "when_to_consult_doctor": ["यदि काला मल, तेज पेट दर्द या सांस लेने में दिक्कत हो।"],
        },
        "hinglish": {
            "general_uses": ["Sujan, joint/muscle pain, sir dard aur period cramps kam karti hai.", "Bukhar kam karne mein madad karti hai."],
            "common_side_effects": ["Pet me jalan, acidity ya indigestion.", "Halki matli ya chakkar."],
            "precautions": ["Pet me jalan se bachne ke liye aksar khaane ke saath li jaati hai.", "Ulcer, kidney problem, asthma ya high BP ho toh doctor se consult karein."],
            "important_interactions": ["Blood thinners (Warfarin, Aspirin) ke saath bleeding risk badhta hai.", "Doosre NSAIDs ke saath na lein."],
            "when_to_consult_doctor": ["Agar black stool, tez pet dard ya breathing problem ho."],
        },
    },
    "cetirizine": {
        "kn": {
            "general_uses": ["ಸೀನುವಿಕೆ, ನೆಗಡಿ, ಕಣ್ಣು ನೀರು ಬರುವುದು ಮತ್ತು ಗಂಟಲು ತುರಿಕೆಯಂತಹ ಅಲರ್ಜಿ ಲಕ್ಷಣಗಳನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ.", "ಚರ್ಮದ ತುರಿಕೆ ಮತ್ತು ದದ್ದುಗಳಿಗೆ ಸಹಾಯಕ."],
            "common_side_effects": ["ಕೆಲವರಲ್ಲಿ ಸೌಮ್ಯ ನಿದ್ರೆ ಅಥವಾ ಆಯಾಸ.", "ಬಾಯಿ ಒಣಗುವುದು."],
            "precautions": ["ನಿದ್ರೆ ಬರುವಂತಿದ್ದರೆ ವಾಹನ ಚಲಾಯಿಸುವಾಗ ಎಚ್ಚರ ವಹಿಸಿ.", "ಕಿಡ್ನಿ ಸಮಸ್ಯೆ ಇದ್ದರೆ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ."],
            "important_interactions": ["ಮದ್ಯಪಾನ ಮತ್ತು ನಿದ್ರೆ ಬರಿಸುವ ಔಷಧಿಗಳು ಮಂಪರು ಹೆಚ್ಚಿಸಬಹುದು."],
            "when_to_consult_doctor": ["ಮುಖ/ತುಟಿ ಊತ ಅಥವಾ ಉಸಿರಾಟದ ತೊಂದರೆ ಇದ್ದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ."],
        },
        "hi": {
            "general_uses": ["छींक, नाक बहना, आंखों से पानी आना और एलर्जी की खुजली से राहत देती है।", "त्वचा की खुजली और पित्ती (hives) में सहायक।"],
            "common_side_effects": ["कुछ लोगों में हल्की नींद या सुस्ती।", "मुंह सूखना।"],
            "precautions": ["नींद आने पर वाहन चलाने में सावधानी रखें।", "किडनी की समस्या होने पर डॉक्टर से सलाह लें।"],
            "important_interactions": ["शराब और नींद लाने वाली दवाइयों के साथ सुस्ती बढ़ सकती है।"],
            "when_to_consult_doctor": ["चेहरे/होंठ पर सूजन या सांस लेने में तकलीफ हो तो तुरंत आपातकालीन मदद लें।"],
        },
        "hinglish": {
            "general_uses": ["Chheenk, zukam, aankhon se paani aana aur allergy symptoms kam karti hai.", "Skin khujli aur hives mein madad karti hai."],
            "common_side_effects": ["Kuch logon ko halki neend ya susti.", "Muh sookhna."],
            "precautions": ["Neend aaye toh driving mein savdhani rakhein.", "Kidney issue ho toh doctor se poochein."],
            "important_interactions": ["Alcohol aur sleep medicines ke saath drowsiness badh sakti hai."],
            "when_to_consult_doctor": ["Agar face/lips par sujan ya saans me dikkat ho toh turant emergency care lein."],
        },
    },
    "ors": {
        "kn": {
            "general_uses": ["ಭೇದಿ, ವಾಂತಿ ಅಥವಾ ಬಿಸಿಲಿನಿಂದ ಉಂಟಾಗುವ ನಿರ್ಜಲೀಕರಣವನ್ನು ತಡೆಯಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.", "ದೇಹದ ಸೋಡಿಯಂ, ಪೊಟ್ಯಾಸಿಯಮ್ ಮತ್ತು ನೀರಿನ ಸಮತೋಲನವನ್ನು ಮರುಸ್ಥಾಪಿಸುತ್ತದೆ."],
            "common_side_effects": ["ಶುದ್ಧ ನೀರಿನಲ್ಲಿ ಸರಿಯಾಗಿ ಬೆರೆಸಿದಾಗ ಅತ್ಯಂತ ಸುರಕ್ಷಿತವಾಗಿದೆ."],
            "precautions": ["ಪ್ಯಾಕೆಟ್ ಮೇಲಿನ ಸೂಚನೆಯಂತೆ ಶುದ್ಧ ನೀರಿನಲ್ಲಿ ಮಾತ್ರ ಬೆರೆಸಿ.", "ತೀವ್ರ ಕಿಡ್ನಿ ಸಮಸ್ಯೆ ಇದ್ದರೆ ವೈದ್ಯರ ಸಲಹೆ ಪಡೆಯಿರಿ."],
            "important_interactions": ["ಕಡಿಮೆ ಔಷಧಿ ಪರಸ್ಪರ ಕ್ರಿಯೆಗಳು; ಪೊಟ್ಯಾಸಿಯಮ್ ನಿಯಂತ್ರಣ ಔಷಧಿ ಇದ್ದರೆ ವೈದ್ಯರನ್ನು ಕೇಳಿ."],
            "when_to_consult_doctor": ["ನಿರಂತರ ವಾಂತಿಯಿಂದ ದ್ರವ ಕುಡಿಯಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ ಅಥವಾ ತೀವ್ರ ನಿರ್ಜಲೀಕರಣ ಕಂಡುಬಂದರೆ."],
        },
        "hi": {
            "general_uses": ["दस्त, उल्टी या गर्मी से होने वाले डिहाइड्रेशन की रोकथाम और प्रबंधन में मदद करता है।", "शरीर में सोडियम, पोटैशियम और पानी की कमी पूरी करता है।"],
            "common_side_effects": ["साफ पानी में सही अनुपात में मिलाने पर बहुत सुरक्षित है।"],
            "precautions": ["हमेशा पैकेट के निर्देशानुसार साफ या उबले ठंडे पानी में ही घोलें।", "गंभीर किडनी रोग होने पर डॉक्टर से परामर्श लें।"],
            "important_interactions": ["न्यूनतम दवा परस्पर क्रिया; पोटैशियम नियंत्रित करने वाली दवाइयों पर हों तो डॉक्टर से पूछें।"],
            "when_to_consult_doctor": ["यदि लगातार उल्टी के कारण तरल न रुक रहा हो या गंभीर डिहाइड्रेशन के लक्षण दिखें।"],
        },
        "hinglish": {
            "general_uses": ["Dast, ulti ya garmi se hone wale dehydration ko rokne mein help karta hai.", "Body me sodium, potassium aur fluids restore karta hai."],
            "common_side_effects": ["Saaf paani me sahi tarah mix karne par bahut safe hai."],
            "precautions": ["Hamesha packet par likhe ratio ke hisab se saaf paani me gholein.", "Severe kidney disease ho toh doctor se poochein."],
            "important_interactions": ["Minimal drug interactions; potassium medicines par hon toh doctor se consult karein."],
            "when_to_consult_doctor": ["Agar lagatar ulti se paani na ruk raha ho ya severe dehydration dikhe."],
        },
    },
    "omeprazole": {
        "kn": {
            "general_uses": ["ಆಮ್ಲೀಯತೆ (GERD) ಮತ್ತು ಆಗಾಗ ಬರುವ ಎದೆ ಉರಿಯಲ್ಲಿ ಹೊಟ್ಟೆಯ ಆಮ್ಲವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ.", "ವೈದ್ಯರ ಮೇಲ್ವಿಚಾರಣೆಯಲ್ಲಿ ಹೊಟ್ಟೆ ಹುಣ್ಣು ಮತ್ತು ಗ್ಯಾಸ್ಟ್ರೈಟಿಸ್‌ಗೆ ಬಳಸಲಾಗುತ್ತದೆ."],
            "common_side_effects": ["ಸೌಮ್ಯ ತಲೆನೋವು ಅಥವಾ ಹೊಟ್ಟೆ ಉಬ್ಬರ.", "ವಾಕರಿಕೆ, ಮಲಬದ್ಧತೆ ಅಥವಾ ಸೌಮ್ಯ ಭೇದಿ."],
            "precautions": ["ವೈದ್ಯರ ಸಲಹೆಯಿಲ್ಲದೆ ದೀರ್ಘಕಾಲ ಬಳಸಿದರೆ Magnesium, Vitamin B12 ಅಥವಾ Calcium ಹೀರಿಕೊಳ್ಳುವಿಕೆ ಕಡಿಮೆಯಾಗಬಹುದು.", "ತಕ್ಷಣದ ಶಮನ ನೀಡುವುದಿಲ್ಲ; ಸಾಮಾನ್ಯವಾಗಿ ಕೆಲವು ದಿನಗಳಲ್ಲಿ ಪರಿಣಾಮ ಬೀರುತ್ತದೆ."],
            "important_interactions": ["Clopidogrel (ರಕ್ತ ತೆಳುಗೊಳಿಸುವ ಔಷಧಿ) ಪರಿಣಾಮವನ್ನು ಕಡಿಮೆ ಮಾಡಬಹುದು.", "Methotrexate, Ketoconazole ಮತ್ತು ಕಬ್ಬಿಣದ (Iron) ಪೂರಕಗಳು."],
            "when_to_consult_doctor": ["ನುಂಗಲು ಕಷ್ಟವಾಗುತ್ತಿದ್ದರೆ, ಕಾರಣವಿಲ್ಲದೆ ತೂಕ ಕಡಿಮೆಯಾದರೆ ಅಥವಾ ನಿರಂತರ ವಾಂತಿ ಇದ್ದರೆ.", "ಎದೆ ಉರಿ 2 ವಾರಗಳಿಗಿಂತ ಹೆಚ್ಚು ಮುಂದುವರಿದರೆ."],
        },
        "hi": {
            "general_uses": ["एसिड रिफ्लक्स (GERD) और बार-बार होने वाली सीने की जलन में पेट का एसिड कम करती है।", "डॉक्टर की देखरेख में पेट के अल्सर और गैस्ट्राइटिस में उपयोग की जाती है।"],
            "common_side_effects": ["हल्का सिरदर्द या पेट में गैस।", "मतली, कब्ज या हल्के दस्त।"],
            "precautions": ["बिना डॉक्टर की निगरानी के लंबे समय तक लेने से Magnesium, Vitamin B12 या Calcium का अवशोषण प्रभावित हो सकता है।", "यह एंटासिड की तरह तुरंत राहत नहीं देती; असर दिखने में कुछ दिन लगते हैं।"],
            "important_interactions": ["Clopidogrel का असर कम कर सकती है।", "Methotrexate, Ketoconazole और आयरन सप्लीमेंट्स।"],
            "when_to_consult_doctor": ["निगलने में कठिनाई, बिना कारण वजन घटना या लगातार उल्टी होने पर।", "यदि सीने की जलन 2 सप्ताह से अधिक रहे।"],
        },
        "hinglish": {
            "general_uses": ["Acid reflux (GERD) aur baar-baar hone wali heartburn me stomach acid kam karti hai.", "Doctor ke guidance me stomach ulcer aur gastritis me use hoti hai."],
            "common_side_effects": ["Halka sir dard ya pet me gas.", "Matli, kabz ya loose stools."],
            "precautions": ["Bina doctor ke lambe samay tak lene par Magnesium, Vitamin B12 ya Calcium absorption kam ho sakta hai.", "Instant antacid nahi hai; poora asar kuch din me dikhta hai."],
            "important_interactions": ["Clopidogrel ka asar kam kar sakti hai.", "Methotrexate, Ketoconazole aur iron supplements."],
            "when_to_consult_doctor": ["Niglne me dikkat, unexplained weight loss ya lagatar ulti ho.", "Heartburn 2 hafte se zyada rahe."],
        },
    },
    "pantoprazole": {
        "kn": {
            "general_uses": ["ಆಮ್ಲೀಯತೆ (GERD), ಅನ್ನನಾಳದ ಉರಿಯೂತ ಮತ್ತು ಹೊಟ್ಟೆಯ ಆಮ್ಲ ಸಂಬಂಧಿತ ಕಿರಿಕಿರಿಯನ್ನು ನಿಯಂತ್ರಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ."],
            "common_side_effects": ["ತಲೆನೋವು, ಸೌಮ್ಯ ಭೇದಿ ಅಥವಾ ಹೊಟ್ಟೆ ಅಸ್ವಸ್ಥತೆ.", "ಕೆಲವೊಮ್ಮೆ ತಲೆಸುತ್ತು ಅಥವಾ ಕೀಲು ನೋವು."],
            "precautions": ["ದೀರ್ಘಕಾಲ ಬಳಸುವಾಗ ನಿಯಮಿತವಾಗಿ ವೈದ್ಯರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಬೇಕು.", "ತೀವ್ರ ಯಕೃತ್ತಿನ ಸಮಸ್ಯೆ ಅಥವಾ ಮೂಳೆ ದೌರ್ಬಲ್ಯದ ಅಪಾಯವಿದ್ದರೆ ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ."],
            "important_interactions": ["Warfarin, Methotrexate ಮತ್ತು ಹೀರಿಕೊಳ್ಳಲು ಹೊಟ್ಟೆಯ ಆಮ್ಲ ಬೇಕಾಗುವ ಔಷಧಿಗಳು."],
            "when_to_consult_doctor": ["ತೀವ್ರ ನೀರಿನಂತಹ ಭೇದಿ ಉಂಟಾದರೆ ಅಥವಾ ಲಕ್ಷಣಗಳು ಮುಂದುವರಿದರೆ.", "ಆಮ್ಲೀಯತೆಯೊಂದಿಗೆ ಎದೆ ನೋವು ಅಥವಾ ಕಪ್ಪು ಮಲ ಕಾಣಿಸಿಕೊಂಡರೆ."],
        },
        "hi": {
            "general_uses": ["एसिड रिफ्लक्स (GERD), इसोफेगाइटिस और एसिड से जुड़ी पेट की जलन को नियंत्रित करने में मदद करती है।"],
            "common_side_effects": ["सिरदर्द, हल्के दस्त या पेट में असहजता।", "कभी-कभी चक्कर या जोड़ों में हल्का दर्द।"],
            "precautions": ["लंबे समय तक उपयोग करने पर डॉक्टर से समय-समय पर समीक्षा कराएं।", "गंभीर लिवर समस्या या हड्डियों की कमजोरी होने पर डॉक्टर को बताएं।"],
            "important_interactions": ["Warfarin, Methotrexate और वे दवाइयां जिन्हें अवशोषण के लिए पेट का एसिड चाहिए।"],
            "when_to_consult_doctor": ["यदि गंभीर पानी जैसे दस्त हों या लक्षण ठीक न हों।", "एसिड के लक्षणों के साथ सीने में दर्द या काला मल दिखे।"],
        },
        "hinglish": {
            "general_uses": ["Acid reflux (GERD), esophagitis aur acid-related stomach irritation manage karne me madad karti hai."],
            "common_side_effects": ["Sir dard, halka diarrhea ya pet me discomfort.", "Kabhi-kabhi chakkar ya joint ache."],
            "precautions": ["Long-term use par doctor se periodic review karwayein.", "Liver issue ya osteoporosis risk ho toh doctor ko batayein."],
            "important_interactions": ["Warfarin, Methotrexate aur stomach acid par depend karne wali medicines."],
            "when_to_consult_doctor": ["Agar severe watery diarrhea ho ya symptoms theek na hon.", "Agar chest pain ya black stools dikhein."],
        },
    },
    "amoxicillin": {
        "kn": {
            "general_uses": ["ನಿರ್ದಿಷ್ಟ ಬ್ಯಾಕ್ಟೀರಿಯಾ ಸೋಂಕುಗಳಿಗೆ (ಕಿವಿ, ಗಂಟಲು, ಹಲ್ಲು ಅಥವಾ ಎದೆಯ ಸೋಂಕು) ವೈದ್ಯರು ಸೂಚಿಸುತ್ತಾರೆ.", "ಸಾಮಾನ್ಯ ಶೀತ ಅಥವಾ ಫ್ಲೂ ನಂತಹ ವೈರಲ್ ಕಾಯಿಲೆಗಳಿಗೆ ಇದು ಕೆಲಸ ಮಾಡುವುದಿಲ್ಲ."],
            "common_side_effects": ["ಸೌಮ್ಯ ಭೇದಿ.", "ವಾಕರಿಕೆ ಅಥವಾ ಹೊಟ್ಟೆ ಅಸ್ವಸ್ಥತೆ.", "ಚರ್ಮದ ದದ್ದು (ಯಾವಾಗಲೂ ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ)."],
            "precautions": ["ವೈದ್ಯರ ಚೀಟಿಯಿಲ್ಲದೆ ಎಂದಿಗೂ ಆಂಟಿಬಯೋಟಿಕ್ ತೆಗೆದುಕೊಳ್ಳಬೇಡಿ.", "Penicillin ಅಲರ್ಜಿ ಇದ್ದರೆ ಬಳಸಬೇಡಿ.", "ವೈದ್ಯರು ಸೂಚಿಸಿದ ಸಂಪೂರ್ಣ ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಳಿಸಿ."],
            "important_interactions": ["Warfarin, Methotrexate ಮತ್ತು Allopurinol (ದದ್ದು ಬರುವ ಅಪಾಯ ಹೆಚ್ಚು)."],
            "when_to_consult_doctor": ["ದದ್ದು, ಊತ ಅಥವಾ ಉಸಿರಾಟದ ತೊಂದರೆ ಕಾಣಿಸಿಕೊಂಡರೆ ತಕ್ಷಣ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ.", "ತೀವ್ರ ನಿರಂತರ ಭೇದಿ ಉಂಟಾದರೆ."],
        },
        "hi": {
            "general_uses": ["डॉक्टर द्वारा विशेष बैक्टीरियल संक्रमण (जैसे कान, गले, दांत या छाती के संक्रमण) के लिए दी जाती है।", "यह सामान्य सर्दी या फ्लू जैसे वायरल संक्रमण पर असर नहीं करती।"],
            "common_side_effects": ["हल्के दस्त।", "मतली या पेट खराब होना।", "त्वचा पर चकत्ते (डॉक्टर को तुरंत बताएं)।"],
            "precautions": ["बिना डॉक्टर के पर्चे के कभी एंटीबायोटिक न लें।", "Penicillin से एलर्जी होने पर इसका उपयोग न करें।", "डॉक्टर द्वारा बताया गया पूरा कोर्स पूरा करें।"],
            "important_interactions": ["Warfarin, Methotrexate और Allopurinol।"],
            "when_to_consult_doctor": ["यदि पित्ती, सूजन, सांस में घरघराहट या चकत्ते दिखें तो तुरंत डॉक्टर से मिलें।", "दवा के दौरान या बाद में गंभीर दस्त होने पर।"],
        },
        "hinglish": {
            "general_uses": ["Doctors specific bacterial infections (kaan, gala, daant ya chest infection) ke liye prescribe karte hain.", "Viral sardi ya flu par kaam NAHI karti."],
            "common_side_effects": ["Halke dast.", "Matli ya stomach upset.", "Skin rash (doctor ko zaroor batayein)."],
            "precautions": ["Bina prescription ke antibiotic kabhi na lein.", "Penicillin allergy ho toh bilkul na lein.", "Prescribed poora course complete karein."],
            "important_interactions": ["Warfarin, Methotrexate aur Allopurinol."],
            "when_to_consult_doctor": ["Agar hives, sujan, wheezing ya rash aaye toh turant doctor se milein.", "Severe diarrhea hone par."],
        },
    },
    "azithromycin": {
        "kn": {
            "general_uses": ["ಕೆಲವು ಬ್ಯಾಕ್ಟೀರಿಯಾ ಶ್ವಾಸಕೋಶ, ಕಿವಿ ಅಥವಾ ಚರ್ಮದ ಸೋಂಕುಗಳಿಗೆ ವೈದ್ಯರು ಸೂಚಿಸುತ್ತಾರೆ.", "ವೈರಲ್ ಸೋಂಕುಗಳ ವಿರುದ್ಧ ಪರಿಣಾಮಕಾರಿಯಲ್ಲ."],
            "common_side_effects": ["ವಾಕರಿಕೆ, ಹೊಟ್ಟೆ ಸೆಳೆತ ಅಥವಾ ಭೇದಿ.", "ಸೌಮ್ಯ ತಲೆನೋವು."],
            "precautions": ["ವೈದ್ಯರ ಚೀಟಿ ಕಡ್ಡಾಯ; ಅನಗತ್ಯ ಬಳಕೆಯಿಂದ ಆಂಟಿಬಯೋಟಿಕ್ ಪ್ರತಿರೋಧ ಹೆಚ್ಚುತ್ತದೆ.", "ಹೃದಯ ಬಡಿತದ ಸಮಸ್ಯೆ (QT prolongation) ಅಥವಾ ಯಕೃತ್ತಿನ ಕಾಯಿಲೆ ಇದ್ದರೆ ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ."],
            "important_interactions": ["ಹೃದಯ ಬಡಿತದ ಔಷಧಿಗಳು (Amiodarone, Sotalol), Warfarin ಮತ್ತು ಕೆಲವು ಆಂಟಾಸಿಡ್‌ಗಳು."],
            "when_to_consult_doctor": ["ಅನಿಯಮಿತ ಹೃದಯ ಬಡಿತ, ಮೂರ್ಛೆ, ಕಾಮಾಲೆ ಅಥವಾ ಅಲರ್ಜಿ ಲಕ್ಷಣ ಕಂಡುಬಂದರೆ.", "ಯಾವುದೇ ಜ್ವರ/ಕೆಮ್ಮಿಗೆ ತೆಗೆದುಕೊಳ್ಳುವ ಮೊದಲು ವೈದ್ಯರ ಸಲಹೆ ಪಡೆಯಿರಿ."],
        },
        "hi": {
            "general_uses": ["डॉक्टर द्वारा कुछ बैक्टीरियल श्वसन, कान या त्वचा संक्रमण के लिए प्रिस्क्राइब की जाती है।", "वायरल संक्रमण पर प्रभावी नहीं है।"],
            "common_side_effects": ["मतली, पेट में मरोड़ या दस्त।", "हल्का सिरदर्द।"],
            "precautions": ["केवल डॉक्टर के पर्चे पर लें; अनावश्यक उपयोग से एंटीबायोटिक प्रतिरोध बढ़ता है।", "हृदय गति समस्या (QT prolongation) या लिवर रोग हो तो डॉक्टर को बताएं।"],
            "important_interactions": ["Amiodarone, Sotalol, Warfarin और एल्युमीनियम/मैग्नीशियम युक्त एंटासिड।"],
            "when_to_consult_doctor": ["यदि अनियमित धड़कन, बेहोशी, पीलिया या एलर्जी के लक्षण दिखें।", "किसी भी बुखार या खांसी के लिए लेने से पहले डॉक्टर से पुष्टि करें।"],
        },
        "hinglish": {
            "general_uses": ["Doctors kuch bacterial respiratory, ear ya skin infections ke liye prescribe karte hain.", "Viral infections par kaam nahi karti."],
            "common_side_effects": ["Matli, pet me marod ya loose stools.", "Halka sir dard."],
            "precautions": ["Prescription-only medicine hai; misuse se antibiotic resistance badhta hai.", "Heart rhythm issue (QT prolongation) ya liver disease ho toh doctor ko batayein."],
            "important_interactions": ["Amiodarone, Sotalol, Warfarin aur kuch antacids."],
            "when_to_consult_doctor": ["Irregular heartbeat, behoshi, peeliya ya allergy dikhe toh turant doctor se milein."],
        },
    },
    "metformin": {
        "kn": {
            "general_uses": ["ಟೈಪ್ 2 ಮಧುಮೇಹದಲ್ಲಿ (Type 2 Diabetes) ರಕ್ತದ ಸಕ್ಕರೆ ನಿಯಂತ್ರಿಸಲು ವೈದ್ಯರು ಸೂಚಿಸುವ ಪ್ರಮುಖ ಔಷಧಿ.", "ಕೆಲವೊಮ್ಮೆ ವೈದ್ಯರ ಸಲಹೆಯಂತೆ PCOS / ಇನ್ಸುಲಿನ್ ಪ್ರತಿರೋಧಕ್ಕೆ ಬಳಸಲಾಗುತ್ತದೆ."],
            "common_side_effects": ["ಹೊಟ್ಟೆ ಅಸ್ವಸ್ಥತೆ, ಉಬ್ಬರ, ವಾಕರಿಕೆ ಅಥವಾ ಭೇದಿ (ಸಾಮಾನ್ಯವಾಗಿ ಕ್ರಮೇಣ ಕಡಿಮೆಯಾಗುತ್ತದೆ).", "ಬಾಯಿಯಲ್ಲಿ ಲೋಹದ ರುಚಿ."],
            "precautions": ["ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ಕಿಡ್ನಿ ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು Vitamin B12 ನಿಯಮಿತವಾಗಿ ಪರೀಕ್ಷಿಸಬೇಕು.", "ಹೆಚ್ಚು ಮದ್ಯಪಾನ ತಪ್ಪಿಸಿ; ಕಾಂಟ್ರಾಸ್ಟ್ ಸ್ಕ್ಯಾನ್ ಮಾಡಿಸುವ ಮೊದಲು ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ."],
            "important_interactions": ["ಹೆಚ್ಚು ಮದ್ಯಪಾನ, ಕಾಂಟ್ರಾಸ್ಟ್ ಡೈ ಮತ್ತು ಕಿಡ್ನಿ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವ ಕೆಲವು ಔಷಧಿಗಳು."],
            "when_to_consult_doctor": ["ಅಸಾಮಾನ್ಯ ತೀವ್ರ ಸ್ನಾಯು ನೋವು, ವೇಗದ ಉಸಿರಾಟ, ತೀವ್ರ ದೌರ್ಬಲ್ಯ ಅಥವಾ ಹೊಟ್ಟೆ ನೋವು ಕಂಡುಬಂದರೆ ತಕ್ಷಣ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ.", "ವೈದ್ಯರ ಸಲಹೆಯಿಲ್ಲದೆ ಮಧುಮೇಹದ ಔಷಧಿ ಬದಲಾಯಿಸಬೇಡಿ."],
        },
        "hi": {
            "general_uses": ["Type 2 Diabetes में ब्लड शुगर नियंत्रित करने के लिए डॉक्टर द्वारा दी जाने वाली प्रमुख दवा।", "कभी-कभी डॉक्टर की देखरेख में PCOS / इंसुलिन प्रतिरोध में दी जाती है।"],
            "common_side_effects": ["पेट खराब होना, गैस, मतली या दस्त (समय के साथ अक्सर कम हो जाते हैं)।", "मुंह में धातु जैसा स्वाद।"],
            "precautions": ["डॉक्टर द्वारा समय-समय पर किडनी फंक्शन और Vitamin B12 की जांच आवश्यक है।", "अधिक शराब से बचें और कॉन्ट्रास्ट स्कैन से पहले डॉक्टर को सूचित करें।"],
            "important_interactions": ["अधिक शराब, आयोडीनयुक्त कॉन्ट्रास्ट डाई और किडनी को प्रभावित करने वाली दवाइयां।"],
            "when_to_consult_doctor": ["यदि असामान्य तेज मांसपेशी दर्द, तेज सांस, अत्यधिक कमजोरी या तेज पेट दर्द हो तो तुरंत डॉक्टर से मिलें।", "डॉक्टर से पूछे बिना शुगर की दवा न बदलें।"],
        },
        "hinglish": {
            "general_uses": ["Type 2 Diabetes me blood sugar control karne ki first-line prescription medicine.", "Kabhi-kabhi doctor guidance me PCOS / insulin resistance me di jaati hai."],
            "common_side_effects": ["Pet kharab hona, bloating, matli ya loose stools.", "Muh me metallic taste."],
            "precautions": ["Doctor ke kehne par regular kidney function aur Vitamin B12 check karwayein.", "Zyada alcohol avoid karein aur contrast scan se pehle doctor ko batayein."],
            "important_interactions": ["Excessive alcohol, contrast dye aur kidney-affecting medicines."],
            "when_to_consult_doctor": ["Agar severe muscle pain, tez saans, extreme weakness ya tez pet dard ho toh turant doctor se milein.", "Bina doctor ke diabetes dose change na karein."],
        },
    },
    "salbutamol": {
        "kn": {
            "general_uses": ["ಅಸ್ತಮಾ ಲಕ್ಷಣಗಳು ಅಥವಾ ಉಸಿರಾಟದ ಶಿಳ್ಳೆ ಶಬ್ದದ (wheezing) ಸಮಯದಲ್ಲಿ ಬಿಗಿಯಾದ ಶ್ವಾಸನಾಳವನ್ನು ಬೇಗನೆ ತೆರೆಯಲು ವೈದ್ಯರು ಸೂಚಿಸುವ ಇನ್ಹೇಲರ್."],
            "common_side_effects": ["ಕೈಗಳಲ್ಲಿ ತಾತ್ಕಾಲಿಕ ನಡುಕ.", "ಸ್ವಲ್ಪ ವೇಗದ ಎದೆ ಬಡಿತ ಅಥವಾ ಸೌಮ್ಯ ಆತಂಕ.", "ಗಂಟಲು ಕಿರಿಕಿರಿ."],
            "precautions": ["ಇನ್ಹೇಲರ್ ಅನ್ನು ಆಗಾಗ ಬಳಸಬೇಕಾದರೆ ಅಸ್ತಮಾ ಸರಿಯಾಗಿ ನಿಯಂತ್ರಣದಲ್ಲಿಲ್ಲ ಎಂದರ್ಥ—ವೈದ್ಯರ ಪರಿಶೀಲನೆ ಅಗತ್ಯ.", "ಹೃದಯ ಬಡಿತದ ಸಮಸ್ಯೆ, ಅಧಿಕ ರಕ್ತದೊತ್ತಡ ಅಥವಾ ಥೈರಾಯ್ಡ್ ಸಮಸ್ಯೆ ಇದ್ದರೆ ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ."],
            "important_interactions": ["Propranolol ನಂತಹ ಬೀಟಾ-ಬ್ಲಾಕರ್‌ಗಳು ಇದರ ಪರಿಣಾಮವನ್ನು ಕಡಿಮೆ ಮಾಡಬಹುದು."],
            "when_to_consult_doctor": ["ಇನ್ಹೇಲರ್ ಬಳಸಿದ ನಂತರವೂ ಉಸಿರಾಟ ಸುಧಾರಿಸದಿದ್ದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ.", "ವಾರಕ್ಕೆ ಎರಡು ಬಾರಿಗಿಂತ ಹೆಚ್ಚು ಬಾರಿ ಬಳಸಬೇಕಾದರೆ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ."],
        },
        "hi": {
            "general_uses": ["अस्थमा या घरघराहट (wheezing) के दौरान सिकुड़ी हुई श्वासनली को तुरंत खोलने के लिए डॉक्टर द्वारा दिया जाने वाला इनहेलर।"],
            "common_side_effects": ["हाथों में अस्थायी कंपन।", "धड़कन थोड़ा तेज होना या हल्की घबराहट।", "गले में हल्की जलन।"],
            "precautions": ["यदि रेस्क्यू इनहेलर बार-बार इस्तेमाल करना पड़े तो डॉक्टर से अस्थमा की समीक्षा कराएं।", "हृदय, हाई बीपी या थायरॉयड की समस्या हो तो डॉक्टर को बताएं।"],
            "important_interactions": ["Propranolol जैसे बीटा-ब्लॉकर इसका असर कम कर सकते हैं।"],
            "when_to_consult_doctor": ["यदि इनहेलर के बाद भी सांस में राहत न मिले तो तुरंत आपातकालीन मदद लें।", "यदि सप्ताह में दो बार से अधिक उपयोग करना पड़े तो डॉक्टर से मिलें।"],
        },
        "hinglish": {
            "general_uses": ["Asthma ya wheezing ke time tight airways ko jaldi kholne ke liye prescribed quick-relief inhaler."],
            "common_side_effects": ["Haathon me temporary kampan (tremor).", "Thodi tez dhadkan ya mild nervousness.", "Gale me irritation."],
            "precautions": ["Baar-baar rescue inhaler ki zaroorat padna poorly controlled asthma ka sign ho sakta hai—doctor se review karwayein.", "Heart, high BP ya thyroid problem ho toh doctor ko batayein."],
            "important_interactions": ["Propranolol jaise beta-blockers iska asar kam kar sakte hain."],
            "when_to_consult_doctor": ["Agar inhaler ke baad bhi saans theek na ho toh turant emergency care lein.", "Hafte me 2 baar se zyada zaroorat pade toh doctor se milein."],
        },
    },
    "aspirin": {
        "kn": {
            "general_uses": ["ಹೃದಯರಕ್ತನಾಳದ ಅಪಾಯ ತಡೆಗಟ್ಟಲು ವೈದ್ಯರ ಮೇಲ್ವಿಚಾರಣೆಯಲ್ಲಿ ಕಡಿಮೆ ಪ್ರಮಾಣದಲ್ಲಿ ಬಳಸಲಾಗುತ್ತದೆ.", "ವಯಸ್ಕರಲ್ಲಿ ನೋವು ಅಥವಾ ಜ್ವರಕ್ಕೂ ಸೂಕ್ತವಾದಾಗ ಬಳಸಲಾಗುತ್ತದೆ."],
            "common_side_effects": ["ಹೊಟ್ಟೆ ಉರಿ, ಆಮ್ಲೀಯತೆ ಅಥವಾ ಸುಲಭವಾಗಿ ಮೂಗೇಟು ಆಗುವುದು.", "ರಕ್ತಸ್ರಾವದ ಪ್ರವೃತ್ತಿ ಹೆಚ್ಚಾಗುವುದು."],
            "precautions": ["ವೈರಲ್ ಜ್ವರವಿರುವ ಮಕ್ಕಳು ಅಥವಾ ಹದಿಹರೆಯದವರಿಗೆ Aspirin ನೀಡಬೇಡಿ (Reye's syndrome ಅಪಾಯ).", "ವೈದ್ಯರ ಸಲಹೆಯಿಲ್ಲದೆ ದೈನಂದಿನ Aspirin ಪ್ರಾರಂಭಿಸಬೇಡಿ ಅಥವಾ ನಿಲ್ಲಿಸಬೇಡಿ."],
            "important_interactions": ["Warfarin, Clopidogrel, Ibuprofen, ಸ್ಟೆರಾಯ್ಡ್‌ಗಳು ಮತ್ತು ಮದ್ಯಪಾನ."],
            "when_to_consult_doctor": ["ಕಿವಿಯಲ್ಲಿ ರಿಂಗಣಿಸುವ ಶಬ್ದ, ಕಪ್ಪು ಮಲ, ಅಸಾಮಾನ್ಯ ಮೂಗೇಟು ಅಥವಾ ಉಸಿರಾಟದ ತೊಂದರೆ ಕಾಣಿಸಿಕೊಂಡರೆ."],
        },
        "hi": {
            "general_uses": ["डॉक्टर की देखरेख में कम मात्रा में हृदय जोखिम की रोकथाम के लिए उपयोग की जाती है।", "वयस्कों में दर्द या बुखार के लिए भी उपयुक्त होने पर उपयोग की जाती है।"],
            "common_side_effects": ["पेट में जलन, एसिडिटी या आसानी से नील पड़ना।", "रक्तस्राव (bleeding) की प्रवृत्ति बढ़ना।"],
            "precautions": ["वायरल बुखार वाले बच्चों या किशोरों को Aspirin न दें (Reye's syndrome का खतरा)।", "डॉक्टर की सलाह के बिना दैनिक Aspirin शुरू या बंद न करें।"],
            "important_interactions": ["Warfarin, Clopidogrel, Ibuprofen, स्टेरॉयड और शराब।"],
            "when_to_consult_doctor": ["यदि कान में घंटी बजना, काला मल, असामान्य नील या सांस में घरघराहट हो।"],
        },
        "hinglish": {
            "general_uses": ["Doctor guidance me low dose par heart risk prevention ke liye use hoti hai.", "Adults me pain ya fever ke liye bhi use hoti hai."],
            "common_side_effects": ["Pet me jalan, acidity ya aasani se neel padna.", "Bleeding tendency badhna."],
            "precautions": ["Viral fever wale bachchon ya teenagers ko Aspirin bilkul na dein (Reye's syndrome risk).", "Doctor ke bina daily Aspirin shuru ya band na karein."],
            "important_interactions": ["Warfarin, Clopidogrel, Ibuprofen, steroids aur alcohol."],
            "when_to_consult_doctor": ["Agar kaan me ringing, black stools, unusual bruising ya wheezing ho."],
        },
    },
    "montelukast": {
        "kn": {
            "general_uses": ["ದೀರ್ಘಕಾಲದ ಅಸ್ತಮಾ ನಿರ್ವಹಣೆ ಮತ್ತು ಅಲರ್ಜಿ ನೆಗಡಿ ನಿಯಂತ್ರಣಕ್ಕೆ ವೈದ್ಯರು ಸೂಚಿಸುತ್ತಾರೆ.", "ಹಠಾತ್ ಅಸ್ತಮಾ ದಾಳಿಗೆ ಇದು ತುರ್ತು ಔಷಧಿ ಅಲ್ಲ."],
            "common_side_effects": ["ತಲೆನೋವು, ಸೌಮ್ಯ ಹೊಟ್ಟೆ ನೋವು ಅಥವಾ ಆಯಾಸ.", "ಕೆಲವರಲ್ಲಿ ಸ್ಪಷ್ಟ ಕನಸುಗಳು ಅಥವಾ ಮನಸ್ಥಿತಿಯ ಬದಲಾವಣೆ."],
            "precautions": ["ಯಾವುದೇ ಹೊಸ ಮನಸ್ಥಿತಿ ಬದಲಾವಣೆ, ಆತಂಕ ಅಥವಾ ನಿದ್ರೆಯ ತೊಂದರೆ ಕಂಡುಬಂದರೆ ತಕ್ಷಣ ವೈದ್ಯರಿಗೆ ತಿಳಿಸಿ."],
            "important_interactions": ["Phenobarbital, Rifampin ಮತ್ತು Gemfibrozil."],
            "when_to_consult_doctor": ["ನಡವಳಿಕೆ, ನಿದ್ರೆ ಅಥವಾ ಮನಸ್ಥಿತಿಯಲ್ಲಿ ಬದಲಾವಣೆ ಕಂಡುಬಂದರೆ.", "ತೀವ್ರ ಉಸಿರಾಟದ ತೊಂದರೆ ಉಂಟಾದರೆ."],
        },
        "hi": {
            "general_uses": ["दीर्घकालिक अस्थमा नियंत्रण और एलर्जिक राइनाइटिस के लिए डॉक्टर द्वारा प्रिस्क्राइब की जाती है।", "यह अचानक अस्थमा अटैक की तुरंत राहत वाली दवा नहीं है।"],
            "common_side_effects": ["सिरदर्द, हल्का पेट दर्द या थकान।", "कुछ लोगों में तेज सपने या मूड में बदलाव।"],
            "precautions": ["यदि मूड में बदलाव, बेचैनी या नींद की समस्या दिखे तो तुरंत डॉक्टर को बताएं।"],
            "important_interactions": ["Phenobarbital, Rifampin और Gemfibrozil।"],
            "when_to_consult_doctor": ["व्यवहार, नींद या मूड में बदलाव दिखने पर।", "अचानक सांस फूलने या घरघराहट होने पर।"],
        },
        "hinglish": {
            "general_uses": ["Long-term asthma control aur allergic rhinitis ke liye prescribed medicine.", "Sudden asthma attack ki rescue dawa NAHI hai."],
            "common_side_effects": ["Sir dard, halka pet dard ya thakan.", "Kuch logon me vivid dreams ya mood changes."],
            "precautions": ["Koi bhi mood change, restlessness ya sleep issue dikhe toh doctor ko turant batayein."],
            "important_interactions": ["Phenobarbital, Rifampin aur Gemfibrozil."],
            "when_to_consult_doctor": ["Mood/sleep changes dikhein ya achanak wheezing/saans phoolna ho."],
        },
    },
    "atorvastatin": {
        "kn": {
            "general_uses": ["ಹೆಚ್ಚಿದ LDL ಕೊಲೆಸ್ಟ್ರಾಲ್ ಮತ್ತು ಟ್ರೈಗ್ಲಿಸರೈಡ್‌ಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಿ ದೀರ್ಘಕಾಲದ ಹೃದಯ ಅಪಾಯ ತಗ್ಗಿಸಲು ವೈದ್ಯರು ಸೂಚಿಸುತ್ತಾರೆ."],
            "common_side_effects": ["ಸೌಮ್ಯ ಸ್ನಾಯು ಅಥವಾ ಕೀಲು ನೋವು.", "ಸೌಮ್ಯ ಜೀರ್ಣಕ್ರಿಯೆ ಅಸ್ವಸ್ಥತೆ ಅಥವಾ ತಲೆನೋವು."],
            "precautions": ["ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ನಿಯಮಿತ ಲಿವರ್ ಎಂಜೈಮ್ ಮತ್ತು ಲಿಪಿಡ್ ರಕ್ತ ಪರೀಕ್ಷೆ ಮಾಡಿಸಬೇಕು.", "ಹೆಚ್ಚಿನ ಪ್ರಮಾಣದ ದ್ರಾಕ್ಷಿಹಣ್ಣಿನ (Grapefruit) ರಸ ತಪ್ಪಿಸಿ."],
            "important_interactions": ["Clarithromycin ನಂತಹ ಕೆಲವು ಆಂಟಿಬಯೋಟಿಕ್‌ಗಳು, ಆಂಟಿಫಂಗಲ್ ಔಷಧಿಗಳು ಮತ್ತು ಹೆಚ್ಚು ಮದ್ಯಪಾನ."],
            "when_to_consult_doctor": ["ಕಾರಣವಿಲ್ಲದೆ ತೀವ್ರ ಸ್ನಾಯು ನೋವು, ದೌರ್ಬಲ್ಯ ಅಥವಾ ಗಾಢ ಕಂದು ಮೂತ್ರ ಕಾಣಿಸಿಕೊಂಡರೆ."],
        },
        "hi": {
            "general_uses": ["बढ़े हुए LDL कोलेस्ट्रॉल और ट्राइग्लिसराइड्स को कम करने तथा हृदय जोखिम घटाने के लिए डॉक्टर द्वारा दी जाती है।"],
            "common_side_effects": ["हल्का मांसपेशी या जोड़ों का दर्द।", "हल्की पाचन समस्या या सिरदर्द।"],
            "precautions": ["डॉक्टर की सलाह से समय-समय पर लिवर और लिपिड ब्लड टेस्ट कराएं।", "अधिक मात्रा में ग्रेपफ्रूट जूस से बचें।"],
            "important_interactions": ["Clarithromycin जैसी कुछ एंटीबायोटिक, एंटीफंगल दवाइयां और अधिक शराब।"],
            "when_to_consult_doctor": ["यदि बिना कारण तेज मांसपेशी दर्द, कमजोरी या गहरा भूरा पेशाब दिखे।"],
        },
        "hinglish": {
            "general_uses": ["High LDL cholesterol aur triglycerides kam karke heart risk ghatane ke liye prescribed medicine."],
            "common_side_effects": ["Halka muscle ya joint ache.", "Mild digestive upset ya headache."],
            "precautions": ["Doctor ke kehne par regular liver enzyme aur lipid blood tests karwayein.", "Zyada grapefruit juice avoid karein."],
            "important_interactions": ["Clarithromycin, antifungals aur heavy alcohol."],
            "when_to_consult_doctor": ["Agar unexplained severe muscle pain, weakness ya dark brown urine dikhe."],
        },
    },
    "vitamin_d3": {
        "kn": {
            "general_uses": ["ಕ್ಯಾಲ್ಸಿಯಂ ಹೀರಿಕೊಳ್ಳುವಿಕೆ, ಮೂಳೆ ಬಲ, ಸ್ನಾಯು ಕಾರ್ಯ ಮತ್ತು ರೋಗನಿರೋಧಕ ಶಕ್ತಿಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ.", "ರಕ್ತ ಪರೀಕ್ಷೆಯಲ್ಲಿ Vitamin D ಕೊರತೆ ಕಂಡುಬಂದಾಗ ಸಾಮಾನ್ಯವಾಗಿ ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ."],
            "common_side_effects": ["ಶಿಫಾರಸು ಮಾಡಿದ ಪ್ರಮಾಣದಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ಸುರಕ್ಷಿತವಾಗಿದೆ.", "ಅತಿಯಾದ ಸೇವನೆಯಿಂದ ವಾಕರಿಕೆ, ಮಲಬದ್ಧತೆ ಅಥವಾ ರಕ್ತದಲ್ಲಿ ಕ್ಯಾಲ್ಸಿಯಂ ಹೆಚ್ಚಾಗಬಹುದು."],
            "precautions": ["ರಕ್ತ ಪರೀಕ್ಷೆಯಿಲ್ಲದೆ ಹೆಚ್ಚಿನ ಡೋಸ್ ಪೂರಕಗಳನ್ನು ನಿರಂತರವಾಗಿ ತೆಗೆದುಕೊಳ್ಳಬೇಡಿ.", "ಕಿಡ್ನಿ ಕಲ್ಲು ಅಥವಾ ಕ್ಯಾಲ್ಸಿಯಂ ಸಮಸ್ಯೆ ಇದ್ದರೆ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ."],
            "important_interactions": ["Thiazide diuretics, ಸ್ಟೆರಾಯ್ಡ್‌ಗಳು ಮತ್ತು Orlistat ನಂತಹ ಕೆಲವು ಔಷಧಿಗಳು."],
            "when_to_consult_doctor": ["ಹೆಚ್ಚಿನ ಶಕ್ತಿಯ ವಾರದ/ತಿಂಗಳ ಡೋಸ್ ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಅಥವಾ ಅತಿಯಾದ ಬಾಯಾರಿಕೆ/ವಾಕರಿಕೆ ಇದ್ದರೆ."],
        },
        "hi": {
            "general_uses": ["कैल्शियम अवशोषण, हड्डियों की मजबूती, मांसपेशियों और प्रतिरक्षा स्वास्थ्य में सहायक है।", "ब्लड टेस्ट में Vitamin D की कमी होने पर अक्सर सलाह दी जाती है।"],
            "common_side_effects": ["निर्धारित पोषण मात्रा में सामान्यतः सुरक्षित है।", "अधिक मात्रा लेने से मतली, कब्ज या रक्त में कैल्शियम बढ़ सकता है।"],
            "precautions": ["समय-समय पर ब्लड टेस्ट कराए बिना उच्च डोज़ लंबे समय तक न लें।", "किडनी स्टोन या कैल्शियम विकार होने पर डॉक्टर से सलाह लें।"],
            "important_interactions": ["Thiazide diuretics, स्टेरॉयड और Orlistat जैसी दवाइयां।"],
            "when_to_consult_doctor": ["उच्च शक्ति वाली साप्ताहिक/मासिक खुराक शुरू करने से पहले या अत्यधिक प्यास/मतली होने पर।"],
        },
        "hinglish": {
            "general_uses": ["Calcium absorption, haddiyon ki mazbooti, muscle aur immune health support karta hai.", "Blood test me Vitamin D deficiency aane par recommend kiya jata hai."],
            "common_side_effects": ["Recommended amount me aam taur par safe hai.", "Zyada lene par matli, kabz ya high blood calcium ho sakta hai."],
            "precautions": ["Periodic blood check ke bina high-dose supplements lambe samay tak na lein.", "Kidney stones ya calcium issue ho toh doctor se poochein."],
            "important_interactions": ["Thiazide diuretics, steroids aur Orlistat."],
            "when_to_consult_doctor": ["High-strength weekly/monthly dose shuru karne se pehle ya zyada pyaas/matli ho toh."],
        },
    },
}

DISEASE_CATEGORY_LABELS = {
    "Neurological": {"kn": "ನರಸಂಬಂಧಿ (Neurological)", "hi": "तंत्रिका संबंधी (Neurological)", "hinglish": "Neurological"},
    "Infectious / Respiratory": {"kn": "ಸೋಂಕು / ಶ್ವಾಸಕೋಶ (Respiratory)", "hi": "संक्रमण / श्वसन (Respiratory)", "hinglish": "Infectious / Respiratory"},
    "Endocrine / Metabolic": {"kn": "ಚಯಾಪಚಯ / ಹಾರ್ಮೋನ್ (Metabolic)", "hi": "चयापचय / हार्मोन (Metabolic)", "hinglish": "Endocrine / Metabolic"},
    "Cardiovascular": {"kn": "ಹೃದಯರಕ್ತನಾಳ (Cardiovascular)", "hi": "हृदय संबंधी (Cardiovascular)", "hinglish": "Cardiovascular"},
    "Gastrointestinal": {"kn": "ಜೀರ್ಣಾಂಗ (Gastrointestinal)", "hi": "पाचन तंत्र (Gastrointestinal)", "hinglish": "Gastrointestinal"},
    "Hematological": {"kn": "ರಕ್ತಸಂಬಂಧಿ (Hematological)", "hi": "रक्त संबंधी (Hematological)", "hinglish": "Hematological"},
    "Respiratory": {"kn": "ಶ್ವಾಸಕೋಶ (Respiratory)", "hi": "श्वसन तंत्र (Respiratory)", "hinglish": "Respiratory"},
    "Urological": {"kn": "ಮೂತ್ರನಾಳ (Urological)", "hi": "मूत्र मार्ग (Urological)", "hinglish": "Urological"},
    "Infectious": {"kn": "ಸೋಂಕು (Infectious)", "hi": "संक्रामक (Infectious)", "hinglish": "Infectious"},
    "Allergy / Respiratory": {"kn": "ಅಲರ್ಜಿ / ಶ್ವಾಸಕೋಶ", "hi": "एलर्जी / श्वसन", "hinglish": "Allergy / Respiratory"},
    "Dermatological": {"kn": "ಚರ್ಮರೋಗ (Dermatological)", "hi": "त्वचा संबंधी (Dermatological)", "hinglish": "Dermatological"},
}

DISEASE_TRANSLATIONS: Dict[str, Dict[str, Dict[str, Any]]] = {
    "migraine": {
        "kn": {
            "name": "ಮೈಗ್ರೇನ್ (Migraine)",
            "overview": "ಮೈಗ್ರೇನ್ ಒಂದು ನರಸಂಬಂಧಿ ಸ್ಥಿತಿಯಾಗಿದ್ದು, ಮಧ್ಯಮದಿಂದ ತೀವ್ರ ತಲೆನೋವು (ಹೆಚ್ಚಾಗಿ ಒಂದು ಬದಿಯಲ್ಲಿ) ಹಾಗೂ ವಾಕರಿಕೆ ಅಥವಾ ಬೆಳಕು/ಶಬ್ದಕ್ಕೆ ಸೂಕ್ಷ್ಮತೆಯನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ.",
            "causes": ["ಮೆದುಳಿನ ನರ ಮಾರ್ಗಗಳು ಮತ್ತು ರಾಸಾಯನಿಕ ಸಂಕೇತಗಳ ಬದಲಾವಣೆ.", "ಒತ್ತಡ, ಊಟ ಬಿಡುವುದು, ನಿದ್ರೆಯ ಕೊರತೆ, ನಿರ್ಜಲೀಕರಣ ಮತ್ತು ಪ್ರಕಾಶಮಾನವಾದ ಬೆಳಕು ಸಾಮಾನ್ಯ ಪ್ರಚೋದಕಗಳು."],
            "symptoms": ["ಒಂದು ಬದಿಯಲ್ಲಿ ಬಡಿಯುವಂತಹ ತಲೆನೋವು", "ವಾಕರಿಕೆ ಅಥವಾ ವಾಂತಿ", "ಬೆಳಕು, ಶಬ್ದ ಅಥವಾ ವಾಸನೆಗೆ ಸೂಕ್ಷ್ಮತೆ"],
            "risk_factors": ["ಕುಟುಂಬದ ಮೈಗ್ರೇನ್ ಇತಿಹಾಸ", "ಹಾರ್ಮೋನ್ ಬದಲಾವಣೆಗಳು", "ಅನಿಯಮಿತ ನಿದ್ರೆ ಮತ್ತು ಒತ್ತಡ"],
            "prevention": ["ನಿಯಮಿತ ನಿದ್ರೆ ಮತ್ತು ಊಟದ ಸಮಯ ಕಾಪಾಡಿ.", "ಸಾಕಷ್ಟು ನೀರು ಕುಡಿಯಿರಿ ಮತ್ತು ಪ್ರಚೋದಕಗಳನ್ನು ಗುರುತಿಸಿ."],
            "treatment_approaches": ["ಶಾಂತ, ಕತ್ತಲೆಯಾದ ಕೋಣೆಯಲ್ಲಿ ವಿಶ್ರಾಂತಿ.", "ವೈದ್ಯರ ಮಾರ್ಗದರ್ಶನದಲ್ಲಿ ನೋವು ನಿವಾರಣೆ ಮತ್ತು ತಡೆಗಟ್ಟುವ ಚಿಕಿತ್ಸೆ."],
            "when_to_seek_attention": ["ಹಠಾತ್ ಅತ್ಯಂತ ತೀವ್ರ ತಲೆನೋವು.", "ಜ್ವರ, ಕುತ್ತಿಗೆ ಬಿಗಿತ, ಗೊಂದಲ, ದೃಷ್ಟಿ ನಷ್ಟ ಅಥವಾ ದೇಹದ ಒಂದು ಬದಿಯ ದೌರ್ಬಲ್ಯ ಇದ್ದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ."],
        },
        "hi": {
            "name": "माइग्रेन (Migraine)",
            "overview": "माइग्रेन एक न्यूरोलॉजिकल स्थिति है जिसमें अक्सर सिर के एक तरफ तेज धड़कने वाला दर्द होता है और साथ में मतली या रोशनी/आवाज से परेशानी होती है।",
            "causes": ["मस्तिष्क की नसों और रासायनिक संकेतों में परिवर्तन।", "तनाव, भोजन छोड़ना, अनियमित नींद, पानी की कमी और तेज रोशनी प्रमुख ट्रिगर हैं।"],
            "symptoms": ["एक तरफ तेज सिरदर्द", "मतली या उल्टी", "रोशनी, आवाज या गंध से संवेदनशीलता"],
            "risk_factors": ["परिवार में माइग्रेन का इतिहास", "हार्मोनल बदलाव", "लगातार तनाव या अनियमित नींद"],
            "prevention": ["नियमित नींद और भोजन का समय रखें।", "पर्याप्त पानी पिएं और अपने ट्रिगर पहचानें।"],
            "treatment_approaches": ["शांत और अंधेरे कमरे में आराम।", "डॉक्टर के मार्गदर्शन में तीव्र राहत और निवारक उपचार।"],
            "when_to_seek_attention": ["अचानक जीवन का सबसे तेज सिरदर्द।", "बुखार, गर्दन में अकड़न, भ्रम, धुंधली दृष्टि या एक तरफ कमजोरी होने पर तुरंत आपातकालीन मदद लें।"],
        },
        "hinglish": {
            "name": "Migraine",
            "overview": "Migraine ek neurological condition hai jisme moderate se severe sir dard (aksar ek side) ke saath matli ya tez roshni/awaz se dikkat hoti hai.",
            "causes": ["Brain nerve pathways aur chemical messengers ke shifts.", "Stress, skipped meals, irregular sleep, dehydration aur bright lights common triggers hain."],
            "symptoms": ["Ek side tez throbbing headache", "Matli ya ulti", "Light aur sound sensitivity"],
            "risk_factors": ["Family history", "Hormonal changes", "Stress ya irregular sleep"],
            "prevention": ["Regular sleep aur meal timing rakhein.", "Paani khoob piyein aur personal triggers note karein."],
            "treatment_approaches": ["Shaant, andhere kamre me aaram.", "Doctor ke guidance me relief aur preventive treatment."],
            "when_to_seek_attention": ["Achanak sabse tez headache.", "Bukhar, stiff neck, confusion, vision loss ya ek side weakness hone par turant emergency care lein."],
        },
    },
    "influenza": {
        "kn": {
            "name": "ಇನ್‌ಫ್ಲುಯೆಂಜಾ (ಋತುಮಾನದ ಫ್ಲೂ)",
            "overview": "ಇನ್‌ಫ್ಲುಯೆಂಜಾ ಮೂಗು, ಗಂಟಲು ಮತ್ತು ಶ್ವಾಸಕೋಶದ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವ ಸಾಂಕ್ರಾಮಿಕ ವೈರಲ್ ಸೋಂಕು.",
            "causes": ["ಕೆಮ್ಮು ಅಥವಾ ಸೀನಿನ ಹನಿಗಳ ಮೂಲಕ ಹರಡುವ ಇನ್‌ಫ್ಲುಯೆಂಜಾ A/B ವೈರಸ್."],
            "symptoms": ["ಹಠಾತ್ ಜ್ವರ ಮತ್ತು ಚಳಿ", "ಮೈಕೈ ನೋವು", "ಒಣ ಕೆಮ್ಮು ಮತ್ತು ಗಂಟಲು ನೋವು", "ತಲೆನೋವು ಮತ್ತು ತೀವ್ರ ಆಯಾಸ"],
            "risk_factors": ["ಹಿರಿಯರು, ಚಿಕ್ಕ ಮಕ್ಕಳು, ಗರ್ಭಿಣಿಯರು", "ದೀರ್ಘಕಾಲದ ಶ್ವಾಸಕೋಶ ಅಥವಾ ಹೃದಯ ಸಮಸ್ಯೆ"],
            "prevention": ["ವಾರ್ಷಿಕ ಫ್ಲೂ ಲಸಿಕೆ.", "ಕೈಗಳನ್ನು ಆಗಾಗ ತೊಳೆಯುವುದು ಮತ್ತು ಅನಾರೋಗ್ಯವಿದ್ದಾಗ ವಿಶ್ರಾಂತಿ."],
            "treatment_approaches": ["ವಿಶ್ರಾಂತಿ, ಸಾಕಷ್ಟು ದ್ರವ ಮತ್ತು ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ಚಿಕಿತ್ಸೆ."],
            "when_to_seek_attention": ["ಉಸಿರಾಟದ ತೊಂದರೆ, ಎದೆ ನೋವು, ನೀಲಿ ತುಟಿಗಳು ಅಥವಾ ನಿರಂತರ ಹೆಚ್ಚಿನ ಜ್ವರ."],
        },
        "hi": {
            "name": "इन्फ्लूएंजा (मौसमी फ्लू)",
            "overview": "इन्फ्लूएंजा नाक, गले और फेफड़ों को प्रभावित करने वाला एक संक्रामक वायरल संक्रमण है।",
            "causes": ["खांसने या छींकने की बूंदों से फैलने वाला इन्फ्लूएंजा A या B वायरस।"],
            "symptoms": ["अचानक बुखार और ठंड लगना", "बदन और मांसपेशियों में दर्द", "सूखी खांसी और गले में खराश", "सिरदर्द और अधिक थकान"],
            "risk_factors": ["बुजुर्ग, छोटे बच्चे और गर्भवती महिलाएं", "हृदय, फेफड़े या प्रतिरक्षा संबंधी पुरानी समस्याएं"],
            "prevention": ["वार्षिक फ्लू टीकाकरण।", "बार-बार हाथ धोना और बीमार होने पर घर पर आराम करना।"],
            "treatment_approaches": ["आराम, पर्याप्त तरल पदार्थ और डॉक्टर की सलाह से उपयुक्त उपचार।"],
            "when_to_seek_attention": ["सांस लेने में तकलीफ, सीने में दर्द, नीले होंठ या लगातार तेज बुखार।"],
        },
        "hinglish": {
            "name": "Influenza (Seasonal Flu)",
            "overview": "Influenza ek contagious viral infection hai jo naak, gale aur lungs ko affect karta hai.",
            "causes": ["Influenza A ya B virus jo khansi ya chheenk ke droplets se failta hai."],
            "symptoms": ["Achanak bukhar aur thand lagna", "Badan dard", "Sookhi khansi aur gale me kharash", "Sir dard aur zyada thakan"],
            "risk_factors": ["Older adults, chhote bachche, pregnant women", "Chronic heart/lung conditions"],
            "prevention": ["Annual flu vaccine.", "Regular handwashing aur bimar hone par ghar par aaram."],
            "treatment_approaches": ["Aaram, fluids aur doctor-guided care."],
            "when_to_seek_attention": ["Saans phoolna, seene me dard, neele honth ya lagatar tez bukhar."],
        },
    },
    "type2_diabetes": {
        "kn": {
            "name": "ಟೈಪ್ 2 ಮಧುಮೇಹ (Type 2 Diabetes)",
            "overview": "ಟೈಪ್ 2 ಮಧುಮೇಹವು ದೀರ್ಘಕಾಲದ ಚಯಾಪಚಯ ಸ್ಥಿತಿಯಾಗಿದ್ದು, ದೇಹವು ಇನ್ಸುಲಿನ್‌ಗೆ ಸರಿಯಾಗಿ ಪ್ರತಿಕ್ರಿಯಿಸದ ಕಾರಣ ರಕ್ತದಲ್ಲಿನ ಸಕ್ಕರೆ ಮಟ್ಟ ಹೆಚ್ಚಾಗುತ್ತದೆ.",
            "causes": ["ಇನ್ಸುಲಿನ್ ಪ್ರತಿರೋಧ ಮತ್ತು ಮೇದೋಜೀರಕ ಗ್ರಂಥಿಯ ಇನ್ಸುಲಿನ್ ಉತ್ಪಾದನೆ ಕ್ರಮೇಣ ಕಡಿಮೆಯಾಗುವುದು.", "ಆನುವಂಶಿಕತೆ, ತೂಕ, ದೈಹಿಕ ಚಟುವಟಿಕೆ ಕೊರತೆ ಮತ್ತು ಆಹಾರ ಪದ್ಧತಿ."],
            "symptoms": ["ಅತಿಯಾದ ಬಾಯಾರಿಕೆ ಮತ್ತು ಪದೇ ಪದೇ ಮೂತ್ರ ವಿಸರ್ಜನೆ", "ಕಾರಣವಿಲ್ಲದ ಆಯಾಸ", "ಮಂಜಾದ ದೃಷ್ಟಿ", "ಗಾಯಗಳು ನಿಧಾನವಾಗಿ ಮಾಯುವುದು"],
            "risk_factors": ["ಕುಟುಂಬದ ಮಧುಮೇಹ ಇತಿಹಾಸ", "ವ್ಯಾಯಾಮದ ಕೊರತೆ ಮತ್ತು ಹೊಟ್ಟೆಯ ತೂಕ ಹೆಚ್ಚಳ", "ಅಧಿಕ ರಕ್ತದೊತ್ತಡ ಅಥವಾ ಕೊಲೆಸ್ಟ್ರಾಲ್"],
            "prevention": ["ನಾರಿನಂಶ ಹೆಚ್ಚಿರುವ ಸಮತೋಲಿತ ಆಹಾರ ಮತ್ತು ಸಕ್ಕರೆ/ರಿಫೈನ್ಡ್ ಕಾರ್ಬ್ಸ್ ನಿಯಂತ್ರಣ.", "ವಾರಕ್ಕೆ ಕನಿಷ್ಠ 150 ನಿಮಿಷಗಳ ನಿಯಮಿತ ವ್ಯಾಯಾಮ.", "ನಿಯಮಿತ HbA1c / ಫಾಸ್ಟಿಂಗ್ ಗ್ಲೂಕೋಸ್ ಪರೀಕ್ಷೆ."],
            "treatment_approaches": ["ಸಮತೋಲಿತ ಆಹಾರ, ತೂಕ ನಿಯಂತ್ರಣ ಮತ್ತು ನಿಯಮಿತ ವ್ಯಾಯಾಮ.", "ವೈದ್ಯರ ಮಾರ್ಗದರ್ಶನದಲ್ಲಿ ರಕ್ತದ ಸಕ್ಕರೆ ನಿಗಾ ಮತ್ತು ಚಿಕಿತ್ಸೆ."],
            "when_to_seek_attention": ["ರಕ್ತದ ಸಕ್ಕರೆ ತುಂಬಾ ಹೆಚ್ಚಾಗಿ ವಾಕರಿಕೆ, ವಾಂತಿ ಅಥವಾ ವೇಗದ ಉಸಿರಾಟ ಕಂಡುಬಂದರೆ.", "ಕಡಿಮೆ ಸಕ್ಕರೆ ಲಕ್ಷಣಗಳು (ನಡುಕ, ತಣ್ಣನೆ ಬೆವರು, ಗೊಂದಲ).", "ಪಾದಗಳಲ್ಲಿ ಮರಗಟ್ಟುವಿಕೆ ಅಥವಾ ಮಾಯದ ಹುಣ್ಣುಗಳು."],
        },
        "hi": {
            "name": "टाइप 2 मधुमेह (Type 2 Diabetes)",
            "overview": "टाइप 2 डायबिटीज एक दीर्घकालिक स्थिति है जिसमें शरीर इंसुलिन के प्रति प्रतिरोधी हो जाता है या पर्याप्त इंसुलिन नहीं बना पाता, जिससे ब्लड शुगर बढ़ जाता है।",
            "causes": ["इंसुलिन प्रतिरोध और अग्न्याशय से इंसुलिन उत्पादन में धीरे-धीरे कमी।", "आनुवंशिकी, अतिरिक्त वजन, कम शारीरिक गतिविधि और खान-पान।"],
            "symptoms": ["अधिक प्यास लगना और बार-बार पेशाब आना", "बिना कारण थकान", "धुंधली दृष्टि", "घाव देर से भरना"],
            "risk_factors": ["परिवार में डायबिटीज का इतिहास", "शारीरिक निष्क्रियता और बढ़ता वजन", "हाई बीपी या बढ़ा कोलेस्ट्रॉल"],
            "prevention": ["फाइबर युक्त संतुलित भोजन और रिफाइंड शुगर में कमी।", "सप्ताह में कम से कम 150 मिनट नियमित व्यायाम।", "नियमित HbA1c / फास्टिंग ग्लूकोज जांच।"],
            "treatment_approaches": ["संतुलित आहार, वजन प्रबंधन और नियमित व्यायाम।", "ब्लड शुगर निगरानी और डॉक्टर द्वारा निर्देशित उपचार।"],
            "when_to_seek_attention": ["बहुत अधिक शुगर के साथ उल्टी, मतली या तेज सांस।", "लो ब्लड शुगर संकेत (कंपन, ठंडा पसीना, भ्रम)।", "पैरों में सुन्नपन या न भरने वाले घाव।"],
        },
        "hinglish": {
            "name": "Type 2 Diabetes",
            "overview": "Type 2 diabetes ek chronic condition hai jisme body insulin resistance develop karti hai aur blood glucose level normal range se upar rehne lagta hai.",
            "causes": ["Insulin resistance aur pancreas se insulin output kam hona.", "Genetics, weight, inactivity aur dietary habits."],
            "symptoms": ["Zyada pyaas aur baar-baar peshab", "Thakan", "Dhundhla dikhna", "Chot der se theek hona"],
            "risk_factors": ["Family history", "Sedentary lifestyle aur weight gain", "High BP ya cholesterol"],
            "prevention": ["High-fiber balanced diet aur refined carbs kam karein.", "Hafte me kam se kam 150 min exercise.", "Routine HbA1c / fasting glucose test."],
            "treatment_approaches": ["Diet, weight management aur regular exercise.", "Blood sugar monitoring aur doctor-guided therapy."],
            "when_to_seek_attention": ["Bahut high sugar ke saath ulti ya tez saans.", "Low sugar signs (kampan, thanda paseena, confusion).", "Pairon me sunnpan ya non-healing sores."],
        },
    },
    "hypertension": {
        "kn": {
            "name": "ಅಧಿಕ ರಕ್ತದೊತ್ತಡ (Hypertension / High BP)",
            "overview": "ರಕ್ತನಾಳಗಳ ಗೋಡೆಗಳ ಮೇಲೆ ರಕ್ತದ ಒತ್ತಡ ನಿರಂತರವಾಗಿ ಹೆಚ್ಚಾಗಿರುವ ಸ್ಥಿತಿಯೇ ಅಧಿಕ ರಕ್ತದೊತ್ತಡ; ಇದು ಹೃದಯ, ಮೆದುಳು ಮತ್ತು ಕಿಡ್ನಿಗಳ ಮೇಲೆ ಒತ್ತಡ ಹಾಕುತ್ತದೆ.",
            "causes": ["ಆನುವಂಶಿಕತೆ, ವಯಸ್ಸು, ಹೆಚ್ಚು ಉಪ್ಪು ಸೇವನೆ, ಒತ್ತಡ ಮತ್ತು ಜೀವನಶೈಲಿ.", "ಕಿಡ್ನಿ, ಥೈರಾಯ್ಡ್ ಅಥವಾ ಸ್ಲೀಪ್ ಅಪ್ನಿಯಾ ಕಾರಣಗಳಿಂದಲೂ ಉಂಟಾಗಬಹುದು."],
            "symptoms": ["ಹೆಚ್ಚಿನ ಸಂದರ್ಭಗಳಲ್ಲಿ ಯಾವುದೇ ಸ್ಪಷ್ಟ ಲಕ್ಷಣಗಳಿರುವುದಿಲ್ಲ ('ನಿಶ್ಯಬ್ದ ಕಾಯಿಲೆ').", "ಅತಿ ಹೆಚ್ಚಾದಾಗ ಬೆಳಗಿನ ತಲೆನೋವು, ತಲೆಸುತ್ತು, ಎದೆ ಅಸ್ವಸ್ಥತೆ ಅಥವಾ ದೃಷ್ಟಿ ಬದಲಾವಣೆ."],
            "risk_factors": ["ಹೆಚ್ಚು ಉಪ್ಪಿನ ಆಹಾರ ಮತ್ತು ವ್ಯಾಯಾಮದ ಕೊರತೆ", "ಧೂಮಪಾನ, ಮದ್ಯಪಾನ, ಒತ್ತಡ ಮತ್ತು ಕುಟುಂಬ ಇತಿಹಾಸ", "ಮಧುಮೇಹ ಅಥವಾ ಕಿಡ್ನಿ ಕಾಯಿಲೆ"],
            "prevention": ["ಉಪ್ಪಿನ ಪ್ರಮಾಣ ಕಡಿಮೆ ಮಾಡಿ ಮತ್ತು ಹಣ್ಣು-ತರಕಾರಿಗಳನ್ನು ಹೆಚ್ಚಾಗಿ ಸೇವಿಸಿ.", "ನಿಯಮಿತ ವ್ಯಾಯಾಮ, ಉತ್ತಮ ನಿದ್ರೆ ಮತ್ತು ರಕ್ತದೊತ್ತಡ ಪರೀಕ್ಷೆ."],
            "treatment_approaches": ["ಹೃದಯ ಸ್ನೇಹಿ ಆಹಾರ (DASH), ವ್ಯಾಯಾಮ ಮತ್ತು ಒತ್ತಡ ನಿಯಂತ್ರಣ.", "ವೈದ್ಯರು ಸೂಚಿಸಿದ ಬಿಪಿ ಔಷಧಿಗಳನ್ನು ನಿಯಮಿತವಾಗಿ ಪಾಲಿಸುವುದು."],
            "when_to_seek_attention": ["ರಕ್ತದೊತ್ತಡ 180/120 mmHg ಅಥವಾ ಹೆಚ್ಚಿದ್ದರೆ, ವಿಶೇಷವಾಗಿ ಎದೆ ನೋವು, ಉಸಿರಾಟದ ತೊಂದರೆ, ತೀವ್ರ ತಲೆನೋವು ಅಥವಾ ಮಾತು/ದೃಷ್ಟಿ ಬದಲಾವಣೆ ಇದ್ದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ."],
        },
        "hi": {
            "name": "उच्च रक्तचाप (Hypertension / High BP)",
            "overview": "हाई ब्लड प्रेशर तब होता है जब धमनियों पर रक्त का दबाव लगातार अधिक रहता है, जिससे समय के साथ हृदय, मस्तिष्क और गुर्दों पर अतिरिक्त भार पड़ता है।",
            "causes": ["आनुवंशिकी, उम्र, अधिक नमक का सेवन, तनाव और जीवनशैली।", "किडनी रोग, थायरॉयड या स्लीप एपनिया भी कारण हो सकते हैं।"],
            "symptoms": ["अक्सर कोई स्पष्ट लक्षण नहीं होते ('साइलेंट कंडीशन')।", "बहुत अधिक बीपी होने पर सुबह सिरदर्द, चक्कर, सीने में असहजता या धुंधली दृष्टि हो सकती है।"],
            "risk_factors": ["अधिक नमक और कम शारीरिक गतिविधि", "धूम्रपान, शराब, तनाव और पारिवारिक इतिहास", "डायबिटीज या किडनी की समस्या"],
            "prevention": ["नमक कम करें और फल-सब्जियों का सेवन बढ़ाएं।", "नियमित व्यायाम, पर्याप्त नींद और नियमित बीपी जांच।"],
            "treatment_approaches": ["हृदय-स्वस्थ आहार (DASH), व्यायाम और तनाव प्रबंधन।", "डॉक्टर द्वारा निर्धारित दवाइयों की नियमित निगरानी।"],
            "when_to_seek_attention": ["बीपी 180/120 mmHg या अधिक होने पर, खासकर सीने में दर्द, सांस फूलना, तेज सिरदर्द या बोलने/देखने में बदलाव होने पर तुरंत आपातकालीन मदद लें।"],
        },
        "hinglish": {
            "name": "Hypertension (High Blood Pressure)",
            "overview": "Hypertension me arteries par blood pressure lagatar high rehta hai, jo heart, brain aur kidneys par extra strain daalta hai.",
            "causes": ["Genetics, age, zyada namak, stress aur lifestyle factors.", "Kidney disease, thyroid ya sleep apnea bhi wajah ho sakti hai."],
            "symptoms": ["Aksar koi lakshan nahi dikhte ('silent condition').", "Bahut high hone par subah sir dard, chakkar, chest discomfort ya vision changes."],
            "risk_factors": ["High-salt diet aur kam exercise", "Smoking, alcohol, chronic stress", "Diabetes ya kidney disease"],
            "prevention": ["Namak kam karein aur fruits-vegetables khayein.", "Regular exercise, achhi neend aur routine BP check."],
            "treatment_approaches": ["DASH diet, exercise aur stress management.", "Doctor-prescribed BP medicines aur regular monitoring."],
            "when_to_seek_attention": ["BP >= 180/120 mmHg, khaaskar chest pain, saans phoolna, tez sir dard ya speech/vision changes ke saath (emergency)."],
        },
    },
    "gerd": {
        "kn": {
            "name": "ಆಮ್ಲೀಯತೆ / GERD (Acid Reflux)",
            "overview": "ಹೊಟ್ಟೆಯ ಆಮ್ಲವು ಪದೇ ಪದೇ ಅನ್ನನಾಳಕ್ಕೆ ಮೇಲೇರಿ ಎದೆ ಉರಿ ಮತ್ತು ಹುಳಿ ತೇಗನ್ನು ಉಂಟುಮಾಡುವ ಸ್ಥಿತಿಯೇ GERD.",
            "causes": ["ಅನ್ನನಾಳದ ಕೆಳಗಿನ ಸ್ನಾಯು ದುರ್ಬಲಗೊಳ್ಳುವುದು.", "ತಡರಾತ್ರಿ ಭಾರೀ ಊಟ, ಮಸಾಲೆಯುಕ್ತ/ಎಣ್ಣೆ ಆಹಾರ, ಕೆಫೀನ್ ಅಥವಾ ಬೊಜ್ಜು."],
            "symptoms": ["ಊಟದ ನಂತರ ಅಥವಾ ಮಲಗಿದಾಗ ಎದೆ ಉರಿ (Heartburn)", "ಗಂಟಲಿಗೆ ಹುಳಿ/ಕಹಿ ದ್ರವ ಬರುವುದು", "ಹೊಟ್ಟೆ ಉಬ್ಬರ ಅಥವಾ ಗಂಟಲು ಸರಿಪಡಿಸಿಕೊಳ್ಳುವಿಕೆ"],
            "risk_factors": ["ಊಟದ ತಕ್ಷಣ ಮಲಗುವುದು", "ಧೂಮಪಾನ, ಮದ್ಯಪಾನ, ಅಧಿಕ ತೂಕ ಅಥವಾ ಗರ್ಭಧಾರಣೆ"],
            "prevention": ["ಸಣ್ಣ ಪ್ರಮಾಣದ ಊಟ ಮಾಡಿ ಮತ್ತು ಊಟದ 2–3 ಗಂಟೆ ನಂತರವೇ ಮಲಗಿ.", "ತಲೆಯ ಭಾಗವನ್ನು ಸ್ವಲ್ಪ ಎತ್ತರಿಸಿ ಮಲಗಿ ಮತ್ತು ಪ್ರಚೋದಕ ಆಹಾರ ತಪ್ಪಿಸಿ."],
            "treatment_approaches": ["ಆಹಾರ ಮತ್ತು ಊಟದ ಸಮಯದ ಬದಲಾವಣೆ.", "ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ಆಮ್ಲ ಕಡಿಮೆ ಮಾಡುವ ಔಷಧಿಗಳು."],
            "when_to_seek_attention": ["ಎದೆ ನೋವಿನೊಂದಿಗೆ ಉಸಿರಾಟದ ತೊಂದರೆ, ಬೆವರು ಅಥವಾ ತೋಳು/ದವಡೆ ನೋವು ಇದ್ದರೆ ತಕ್ಷಣ ಹೃದಯ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ.", "ನುಂಗಲು ಕಷ್ಟ, ತೂಕ ನಷ್ಟ ಅಥವಾ ರಕ್ತ ವಾಂತಿ."],
        },
        "hi": {
            "name": "एसिड रिफ्लक्स / GERD",
            "overview": "GERD में पेट का एसिड बार-बार भोजन नली में ऊपर आ जाता है, जिससे सीने में जलन (हार्टबर्न) और खट्टी डकारें होती हैं।",
            "causes": ["भोजन नली के निचले वाल्व का ढीला पड़ना।", "देर रात भारी भोजन, मसालेदार/तला भोजन, कैफीन या मोटापा।"],
            "symptoms": ["खाने या लेटने के बाद सीने में जलन", "गले में खट्टा या कड़वा स्वाद आना", "पेट फूलना या गले में हल्की खराश"],
            "risk_factors": ["खाने के तुरंत बाद लेटना", "धूम्रपान, शराब, अधिक वजन या गर्भावस्था"],
            "prevention": ["थोड़ा-थोड़ा खाएं और भोजन के 2–3 घंटे बाद ही लेटें।", "सिरहाना थोड़ा ऊंचा रखें और ट्रिगर भोजन से बचें।"],
            "treatment_approaches": ["खान-पान और समय में सुधार।", "डॉक्टर की सलाह से एसिड कम करने वाली दवाइयां।"],
            "when_to_seek_attention": ["सीने में दर्द के साथ सांस फूलना, पसीना या जबड़े/बांह में दर्द हो (पहले हृदय आपातकाल की जांच कराएं)।", "निगलने में कठिनाई या खून की उल्टी।"],
        },
        "hinglish": {
            "name": "GERD (Acid Reflux / Acidity)",
            "overview": "GERD me stomach acid baar-baar food pipe me upar aata hai, jisse seene me jalan (heartburn) aur khatti dakar hoti hai.",
            "causes": ["Lower esophageal valve ka weak hona.", "Late/heavy meals, spicy/oily food, caffeine ya obesity."],
            "symptoms": ["Khaane ya letne ke baad seene me jalan", "Gale me khatta/kadwa paani aana", "Upper stomach bloating"],
            "risk_factors": ["Khaane ke turant baad letna", "Smoking, alcohol, excess weight"],
            "prevention": ["Chhote meals lein aur khaane ke 2–3 ghante baad letein.", "Trigger foods kam karein aur sir thoda upar rakh kar soyein."],
            "treatment_approaches": ["Diet aur meal timing improvement.", "Doctor-guided acid-reducing medicines."],
            "when_to_seek_attention": ["Chest pain ke saath saans phoolna, paseena ya arm/jaw pain (heart emergency rule out karein).", "Niglne me dikkat ya khoon ki ulti."],
        },
    },
    "gastroenteritis": {
        "kn": {
            "name": "ತೀವ್ರ ಜೀರ್ಣಾಂಗ ಉರಿಯೂತ (Acute Gastroenteritis)",
            "overview": "ಕಲುಷಿತ ಆಹಾರ, ನೀರು ಅಥವಾ ಸೋಂಕಿನಿಂದ ಹೊಟ್ಟೆ ಮತ್ತು ಕರುಳಿನಲ್ಲಿ ಉರಿಯೂತ ಉಂಟಾಗುವ ಸ್ಥಿತಿಯೇ ಗ್ಯಾಸ್ಟ್ರೋಎಂಟರೈಟಿಸ್.",
            "causes": ["ವೈರಸ್‌ಗಳು (Norovirus, Rotavirus), ಬ್ಯಾಕ್ಟೀರಿಯಾ ಅಥವಾ ಪರಾವಲಂಬಿಗಳು."],
            "symptoms": ["ನೀರಿನಂತಹ ಭೇದಿ ಮತ್ತು ಹೊಟ್ಟೆ ಸೆಳೆತ", "ವಾಕರಿಕೆ ಮತ್ತು ವಾಂತಿ", "ಸೌಮ್ಯ ಜ್ವರ, ಮೈಕೈ ನೋವು ಮತ್ತು ಆಯಾಸ"],
            "risk_factors": ["ಅಶುದ್ಧ ಕುಡಿಯುವ ನೀರು ಅಥವಾ ಸರಿಯಾಗಿ ಸಂಗ್ರಹಿಸದ ಆಹಾರ", "ಸೋಂಕಿತ ವ್ಯಕ್ತಿಗಳ ನಿಕಟ ಸಂಪರ್ಕ"],
            "prevention": ["ಊಟದ ಮೊದಲು ಮತ್ತು ಶೌಚಾಲಯದ ನಂತರ ಸಾಬೂನಿನಿಂದ ಕೈ ತೊಳೆಯಿರಿ.", "ಶುದ್ಧ/ಕುದಿಸಿ ಆರಿಸಿದ ನೀರು ಕುಡಿಯಿರಿ."],
            "treatment_approaches": ["ಸ್ವಲ್ಪ ಸ್ವಲ್ಪವಾಗಿ ORS ಮತ್ತು ಶುದ್ಧ ದ್ರವಗಳನ್ನು ಸೇವಿಸಿ.", "ಹಸಿವು ಮರಳಿದಂತೆ ಸೌಮ್ಯ ಆಹಾರ; ತೀವ್ರವಾಗಿದ್ದರೆ ವೈದ್ಯರ ತಪಾಸಣೆ."],
            "when_to_seek_attention": ["ನಿರ್ಜಲೀಕರಣದ ಲಕ್ಷಣಗಳು (ತಲೆಸುತ್ತು, ಒಣ ಬಾಯಿ, ಮೂತ್ರ ತುಂಬಾ ಕಡಿಮೆ).", "ಮಲದಲ್ಲಿ ರಕ್ತ, ಹೆಚ್ಚಿನ ಜ್ವರ, ತೀವ್ರ ಹೊಟ್ಟೆ ನೋವು ಅಥವಾ 24 ಗಂಟೆಗೂ ಹೆಚ್ಚು ದ್ರವ ನಿಲ್ಲದಿರುವುದು."],
        },
        "hi": {
            "name": "तीव्र गैस्ट्रोएंटेराइटिस (पेट का संक्रमण)",
            "overview": "दूषित भोजन, पानी या संक्रमण के कारण पेट और आंतों में सूजन को तीव्र गैस्ट्रोएंटेराइटिस कहते हैं।",
            "causes": ["वायरस (Norovirus, Rotavirus), बैक्टीरिया या परजीवी।"],
            "symptoms": ["पानी जैसे दस्त और पेट में मरोड़", "मतली और उल्टी", "हल्का बुखार, बदन दर्द और थकान"],
            "risk_factors": ["अशुद्ध पानी या बासी/असुरक्षित भोजन", "संक्रमित व्यक्ति के संपर्क में आना"],
            "prevention": ["खाने से पहले और शौच के बाद साबुन से हाथ धोएं।", "साफ या उबला पानी पिएं।"],
            "treatment_approaches": ["थोड़ा-थोड़ा करके ORS और तरल पदार्थ लें।", "हल्का व सुपाच्य भोजन; गंभीर होने पर डॉक्टर से मिलें।"],
            "when_to_seek_attention": ["डिहाइड्रेशन के संकेत (चक्कर, सूखा मुंह, बहुत कम पेशाब)।", "मल में खून, तेज बुखार, तेज पेट दर्द या 24 घंटे से तरल न रुकना।"],
        },
        "hinglish": {
            "name": "Acute Gastroenteritis (Stomach Infection)",
            "overview": "Contaminated food, paani ya infection se pet aur aanton me sujan ko acute gastroenteritis kehte hain.",
            "causes": ["Viruses (norovirus, rotavirus), bacteria ya parasites."],
            "symptoms": ["Paani jaise dast aur pet me marod", "Matli aur ulti", "Halka bukhar aur thakan"],
            "risk_factors": ["Ganda paani ya unhygienic khana", "Infected person se contact"],
            "prevention": ["Khaane se pehle aur washroom ke baad sabun se haath dhoyein.", "Clean/filtered paani piyein."],
            "treatment_approaches": ["Chhote-chhote sips me ORS aur fluids lein.", "Halka khana; severe hone par doctor checkup."],
            "when_to_seek_attention": ["Dehydration signs (chakkar, sookha muh, kam peshab).", "Stool me khoon, tez bukhar, tez pet dard ya fluids na rukna."],
        },
    },
    "anemia": {
        "kn": {
            "name": "ಕಬ್ಬಿಣದ ಕೊರತೆಯ ರಕ್ತಹೀನತೆ (Iron-Deficiency Anemia)",
            "overview": "ಹಿಮೋಗ್ಲೋಬಿನ್ ತಯಾರಿಸಲು ದೇಹದಲ್ಲಿ ಸಾಕಷ್ಟು ಕಬ್ಬಿಣಾಂಶ ಇಲ್ಲದಿದ್ದಾಗ ಕಬ್ಬಿಣದ ಕೊರತೆಯ ರಕ್ತಹೀನತೆ ಉಂಟಾಗುತ್ತದೆ.",
            "causes": ["ಆಹಾರದಲ್ಲಿ ಕಬ್ಬಿಣಾಂಶದ ಕೊರತೆ ಅಥವಾ ಹೀರಿಕೊಳ್ಳುವಿಕೆ ಕಡಿಮೆಯಾಗುವುದು.", "ದೀರ್ಘಕಾಲದ ರಕ್ತಸ್ರಾವ (ಅತಿಯಾದ ಮುಟ್ಟು ಇತ್ಯಾದಿ) ಅಥವಾ ಗರ್ಭಧಾರಣೆ."],
            "symptoms": ["ನಿರಂತರ ಆಯಾಸ ಮತ್ತು ದೌರ್ಬಲ್ಯ", "ತಲೆಸುತ್ತು", "ಬಿಳಿಚಿಕೊಂಡ ಚರ್ಮ, ತಣ್ಣಗಿರುವ ಕೈಕಾಲು", "ಸ್ವಲ್ಪ ಶ್ರಮಕ್ಕೂ ಉಸಿರುಗಟ್ಟುವಿಕೆ ಅಥವಾ ವೇಗದ ಎದೆ ಬಡಿತ"],
            "risk_factors": ["ಅತಿಯಾದ ಋತುಸ್ರಾವ ಅಥವಾ ಗರ್ಭಧಾರಣೆ", "ಕಬ್ಬಿಣಾಂಶ ಕಡಿಮೆ ಇರುವ ಆಹಾರ"],
            "prevention": ["ಪಾಲಕ್, ಬೇಳೆಕಾಳು, ಬೀನ್ಸ್ ಮುಂತಾದ ಕಬ್ಬಿಣಾಂಶಯುಕ್ತ ಆಹಾರವನ್ನು Vitamin C ಜೊತೆಗೆ ಸೇವಿಸಿ.", "ಲಕ್ಷಣಗಳು ಮುಂದುವರಿದರೆ CBC / Ferritin ಪರೀಕ್ಷೆ ಮಾಡಿಸಿ."],
            "treatment_approaches": ["ರಕ್ತ ಪರೀಕ್ಷೆಯ ಮೂಲಕ ಕಾರಣ ದೃಢೀಕರಿಸುವುದು (CBC, Ferritin).", "ವೈದ್ಯರ ಮಾರ್ಗದರ್ಶನದಲ್ಲಿ ಕಬ್ಬಿಣದ ಪೂರಕಗಳು ಮತ್ತು ಮೂಲ ಕಾರಣದ ಚಿಕಿತ್ಸೆ."],
            "when_to_seek_attention": ["ಎದೆ ನೋವು, ಮೂರ್ಛೆ, ತೀವ್ರ ಉಸಿರಾಟದ ತೊಂದರೆ ಅಥವಾ ಅತಿ ವೇಗದ ಹೃದಯ ಬಡಿತ."],
        },
        "hi": {
            "name": "आयरन की कमी से एनीमिया (Iron-Deficiency Anemia)",
            "overview": "जब शरीर में हीमोग्लोबिन बनाने के लिए पर्याप्त आयरन नहीं होता, तो आयरन-डेफिशिएंसी एनीमिया होता है।",
            "causes": ["आहार में आयरन की कमी या खराब अवशोषण।", "लगातार रक्त हानि (जैसे भारी मासिक धर्म) या गर्भावस्था में बढ़ी आवश्यकता।"],
            "symptoms": ["लगातार थकान और कमजोरी", "चक्कर आना", "पीली त्वचा और ठंडे हाथ-पैर", "थोड़ी मेहनत में सांस फूलना या तेज धड़कन"],
            "risk_factors": ["भारी मासिक धर्म या गर्भावस्था", "कम आयरन वाला आहार"],
            "prevention": ["पालक, दाल, बीन्स जैसे आयरन युक्त आहार को Vitamin C के साथ लें।", "लक्षण बने रहने पर CBC / Ferritin जांच कराएं।"],
            "treatment_approaches": ["ब्लड टेस्ट (CBC, Ferritin) से कारण की पुष्टि।", "डॉक्टर के मार्गदर्शन में आयरन सप्लीमेंट और मूल कारण का इलाज।"],
            "when_to_seek_attention": ["सीने में दर्द, बेहोशी, गंभीर सांस फूलना या बहुत तेज धड़कन।"],
        },
        "hinglish": {
            "name": "Iron-Deficiency Anemia (Khoon ki Kami)",
            "overview": "Jab body me hemoglobin banane ke liye enough iron nahi hota, tab iron-deficiency anemia hota hai.",
            "causes": ["Diet me iron ki kami ya poor absorption.", "Heavy periods, chronic blood loss ya pregnancy me zyada demand."],
            "symptoms": ["Lagatar thakan aur kamzori", "Chakkar aana", "Peeli skin, thande haath-pair", "Thoda chalne par saans phoolna"],
            "risk_factors": ["Heavy menstrual bleeding ya pregnancy", "Low-iron diet"],
            "prevention": ["Palak, daal, beans jaise iron-rich foods Vitamin C ke saath khayein.", "CBC / Ferritin test karwayein."],
            "treatment_approaches": ["Blood test (CBC, Ferritin) se cause confirm karna.", "Doctor-guided iron supplement aur root cause treatment."],
            "when_to_seek_attention": ["Chest pain, behoshi, severe breathlessness ya bahut tez heartbeat."],
        },
    },
    "asthma": {
        "kn": {
            "name": "ಅಸ್ತಮಾ (Asthma)",
            "overview": "ಅಸ್ತಮಾ ಒಂದು ದೀರ್ಘಕಾಲದ ಶ್ವಾಸನಾಳದ ಸ್ಥಿತಿಯಾಗಿದ್ದು, ಶ್ವಾಸನಾಳಗಳು ಊದಿಕೊಂಡು ಕಿರಿದಾಗುವುದರಿಂದ ಶಿಳ್ಳೆ ಶಬ್ದ, ಕೆಮ್ಮು ಮತ್ತು ಉಸಿರಾಟದ ತೊಂದರೆ ಉಂಟಾಗುತ್ತದೆ.",
            "causes": ["ಆನುವಂಶಿಕತೆ ಮತ್ತು ಧೂಳು, ಪರಾಗ, ಹೊಗೆ, ತಣ್ಣನೆ ಗಾಳಿ ಅಥವಾ ವೈರಲ್ ಸೋಂಕಿನಂತಹ ಪ್ರಚೋದಕಗಳು."],
            "symptoms": ["ಉಸಿರು ಬಿಡುವಾಗ ಶಿಳ್ಳೆ ಶಬ್ದ (Wheezing)", "ಉಸಿರಾಟದ ತೊಂದರೆ ಮತ್ತು ಎದೆ ಬಿಗಿತ", "ರಾತ್ರಿ ಅಥವಾ ಬೆಳಿಗ್ಗೆ ಹೆಚ್ಚಾಗುವ ಕೆಮ್ಮು"],
            "risk_factors": ["ಅಲರ್ಜಿ, ಎಕ್ಸಿಮಾ ಅಥವಾ ಕುಟುಂಬದ ಅಸ್ತಮಾ ಇತಿಹಾಸ", "ವಾಯು ಮಾಲಿನ್ಯ ಮತ್ತು ಹೊಗೆ"],
            "prevention": ["ತಿಳಿದಿರುವ ಪ್ರಚೋದಕಗಳನ್ನು ತಪ್ಪಿಸಿ.", "ವೈದ್ಯರೊಂದಿಗೆ ವೈಯಕ್ತಿಕ ಅಸ್ತಮಾ ಕ್ರಿಯಾ ಯೋಜನೆ ಪಾಲಿಸಿ."],
            "treatment_approaches": ["ನಿಯಮಿತ ನಿಯಂತ್ರಣ ಇನ್ಹೇಲರ್‌ಗಳು.", "ಹಠಾತ್ ಲಕ್ಷಣಗಳಿಗೆ ವೈದ್ಯರು ಸೂಚಿಸಿದ ತುರ್ತು ಇನ್ಹೇಲರ್."],
            "when_to_seek_attention": ["ಪೂರ್ಣ ವಾಕ್ಯ ಮಾತನಾಡಲು ಕಷ್ಟ, ನೀಲಿ ತುಟಿಗಳು ಅಥವಾ ಇನ್ಹೇಲರ್ ಬಳಸಿದರೂ ಉಸಿರಾಟ ಸುಧಾರಿಸದಿದ್ದರೆ ತಕ್ಷಣ ತುರ್ತು ಚಿಕಿತ್ಸೆ ಪಡೆಯಿರಿ."],
        },
        "hi": {
            "name": "अस्थमा (दमा / Asthma)",
            "overview": "अस्थमा एक दीर्घकालिक श्वसन स्थिति है जिसमें श्वासनली में सूजन और संकुचन के कारण घरघराहट, खांसी और सांस फूलने की समस्या होती है।",
            "causes": ["आनुवंशिकी तथा धूल, पराग, धुआं, ठंडी हवा या वायरल संक्रमण जैसे ट्रिगर।"],
            "symptoms": ["सांस छोड़ते समय सीटी जैसी आवाज (Wheezing)", "सांस फूलना और सीने में जकड़न", "रात या सुबह बढ़ने वाली खांसी"],
            "risk_factors": ["एलर्जी, एक्जिमा या पारिवारिक इतिहास", "वायु प्रदूषण और धुआं"],
            "prevention": ["अपने ट्रिगर पहचानें और उनसे बचें।", "डॉक्टर के साथ अस्थमा एक्शन प्लान का पालन करें।"],
            "treatment_approaches": ["सूजन नियंत्रित करने वाले कंट्रोलर इनहेलर।", "अचानक लक्षणों के लिए निर्धारित रेस्क्यू इनहेलर।"],
            "when_to_seek_attention": ["पूरा वाक्य बोलने में कठिनाई, नीले होंठ या रेस्क्यू इनहेलर से राहत न मिलने पर तुरंत आपातकालीन मदद लें।"],
        },
        "hinglish": {
            "name": "Asthma (Dama)",
            "overview": "Asthma ek chronic airway condition hai jisme airways me sujan aur tightness ki wajah se wheezing, khansi aur saans phoolne ke episodes hote hain.",
            "causes": ["Genetics aur triggers jaise dhool, pollen, dhuan, thandi hawa ya viral infection."],
            "symptoms": ["Saans chhodte waqt seeti jaisi awaz (Wheezing)", "Saans phoolna aur chest tightness", "Raat ya subah zyada khansi"],
            "risk_factors": ["Allergies, eczema ya family history", "Pollution aur smoke exposure"],
            "prevention": ["Triggers se bachein.", "Doctor ke saath Asthma Action Plan follow karein."],
            "treatment_approaches": ["Controller inhalers aur prescribed rescue inhalers."],
            "when_to_seek_attention": ["Poora sentence bolne me dikkat, neele honth ya rescue inhaler se aaram na milna (emergency)."],
        },
    },
    "uti": {
        "kn": {
            "name": "ಮೂತ್ರನಾಳದ ಸೋಂಕು (UTI)",
            "overview": "ಮೂತ್ರ ವ್ಯವಸ್ಥೆಯ ಯಾವುದೇ ಭಾಗದಲ್ಲಿ—ಮುಖ್ಯವಾಗಿ ಮೂತ್ರಕೋಶದಲ್ಲಿ—ಬ್ಯಾಕ್ಟೀರಿಯಾದಿಂದ ಉಂಟಾಗುವ ಸೋಂಕೇ UTI.",
            "causes": ["ಬ್ಯಾಕ್ಟೀರಿಯಾಗಳು (ಹೆಚ್ಚಾಗಿ E. coli) ಮೂತ್ರನಾಳದ ಮೂಲಕ ಮೂತ್ರಕೋಶಕ್ಕೆ ಪ್ರವೇಶಿಸುವುದು."],
            "symptoms": ["ಮೂತ್ರ ಮಾಡುವಾಗ ಉರಿ ಅಥವಾ ನೋವು", "ಪದೇ ಪದೇ ಸ್ವಲ್ಪ ಸ್ವಲ್ಪ ಮೂತ್ರ ಬರುವುದು", "ಮಸುಕಾದ ಅಥವಾ ತೀವ್ರ ವಾಸನೆಯ ಮೂತ್ರ", "ಕೆಳ ಹೊಟ್ಟೆಯಲ್ಲಿ ಒತ್ತಡ"],
            "risk_factors": ["ಕಡಿಮೆ ನೀರು ಕುಡಿಯುವುದು ಅಥವಾ ಮೂತ್ರ ತಡೆಹಿಡಿಯುವುದು", "ಮಧುಮೇಹ ಅಥವಾ ಕಿಡ್ನಿ ಕಲ್ಲು"],
            "prevention": ["ದಿನವಿಡೀ ಸಾಕಷ್ಟು ನೀರು ಕುಡಿಯಿರಿ.", "ಮೂತ್ರ ವಿಸರ್ಜನೆ ತಡಮಾಡಬೇಡಿ ಮತ್ತು ಸ್ವಚ್ಛತೆ ಕಾಪಾಡಿ."],
            "treatment_approaches": ["ವೈದ್ಯರಿಂದ ಮೂತ್ರ ಪರೀಕ್ಷೆ.", "ವೈದ್ಯರು ಸೂಚಿಸಿದ ಆಂಟಿಬಯೋಟಿಕ್ ಚಿಕಿತ್ಸೆ ಮತ್ತು ಸಾಕಷ್ಟು ನೀರು."],
            "when_to_seek_attention": ["ಜ್ವರ, ಚಳಿ, ವಾಕರಿಕೆ/ವಾಂತಿ ಅಥವಾ ಸೊಂಟ/ಬೆನ್ನಿನ ನೋವು (ಕಿಡ್ನಿ ಸೋಂಕಿನ ಸಾಧ್ಯತೆ—ತಕ್ಷಣ ವೈದ್ಯರನ್ನು ಭೇಟಿ ಮಾಡಿ).", "ಗರ್ಭಧಾರಣೆ ಅಥವಾ ಮೂತ್ರದಲ್ಲಿ ರಕ್ತ."],
        },
        "hi": {
            "name": "मूत्र मार्ग संक्रमण (UTI)",
            "overview": "UTI मूत्र प्रणाली—मुख्य रूप से मूत्राशय—में बैक्टीरिया के कारण होने वाला संक्रमण है।",
            "causes": ["बैक्टीरिया (अक्सर E. coli) का मूत्र मार्ग से मूत्राशय में पहुंचना।"],
            "symptoms": ["पेशाब करते समय जलन या दर्द", "बार-बार कम मात्रा में पेशाब आना", "धुंधला या तेज गंध वाला पेशाब", "निचले पेट में दबाव"],
            "risk_factors": ["कम पानी पीना या पेशाब रोकना", "डायबिटीज या किडनी स्टोन"],
            "prevention": ["दिनभर पर्याप्त पानी पिएं।", "पेशाब न रोकें और स्वच्छता रखें।"],
            "treatment_approaches": ["डॉक्टर द्वारा यूरिन जांच।", "डॉक्टर द्वारा निर्धारित एंटीबायोटिक और पर्याप्त हाइड्रेशन।"],
            "when_to_seek_attention": ["बुखार, ठंड लगना, उल्टी या कमर के निचले हिस्से में दर्द (किडनी संक्रमण की संभावना—तुरंत डॉक्टर को दिखाएं)।", "गर्भावस्था या पेशाब में खून।"],
        },
        "hinglish": {
            "name": "Urinary Tract Infection (UTI)",
            "overview": "UTI urinary system—aksar bladder—me bacteria ki wajah se hone wala infection hai.",
            "causes": ["Bacteria (zyadatar E. coli) ka urinary tract me enter karna."],
            "symptoms": ["Peshab me jalan ya dard", "Baar-baar thoda peshab aana", "Cloudy ya strong-smelling urine", "Lower belly pressure"],
            "risk_factors": ["Kam paani peena ya peshab rokna", "Diabetes ya kidney stones"],
            "prevention": ["Din bhar khoob paani piyein.", "Peshab hold na karein aur hygiene rakhein."],
            "treatment_approaches": ["Doctor se urine test aur prescribed antibiotic treatment."],
            "when_to_seek_attention": ["Bukhar, thand lagna, ulti ya kamar/back me dard (kidney infection risk—jaldi doctor se milein).", "Pregnancy ya urine me khoon."],
        },
    },
    "dengue": {
        "kn": {
            "name": "ಡೆಂಗ್ಯೂ ಜ್ವರ (Dengue Fever)",
            "overview": "ಡೆಂಗ್ಯೂ ಎಂಬುದು Aedes ಸೊಳ್ಳೆಗಳ ಕಡಿತದಿಂದ ಹರಡುವ ವೈರಲ್ ಜ್ವರವಾಗಿದೆ.",
            "causes": ["Aedes ಸೊಳ್ಳೆಗಳ ಮೂಲಕ ಹರಡುವ ಡೆಂಗ್ಯೂ ವೈರಸ್ ಸೋಂಕು."],
            "symptoms": ["ಹಠಾತ್ ಹೆಚ್ಚಿನ ಜ್ವರ", "ತೀವ್ರ ತಲೆನೋವು ಮತ್ತು ಕಣ್ಣಿನ ಹಿಂಭಾಗದ ನೋವು", "ತೀವ್ರ ಸ್ನಾಯು ಮತ್ತು ಕೀಲು ನೋವು", "ವಾಕರಿಕೆ, ಆಯಾಸ ಮತ್ತು ಸೌಮ್ಯ ಚರ್ಮದ ದದ್ದು"],
            "risk_factors": ["ಮಳೆಗಾಲದಲ್ಲಿ ಡೆಂಗ್ಯೂ ಪೀಡಿತ ಪ್ರದೇಶಗಳಲ್ಲಿ ವಾಸ/ಪ್ರಯಾಣ", "ಮನೆಯ ಸುತ್ತ ನಿಂತ ನೀರು"],
            "prevention": ["ಮನೆಯ ಸುತ್ತ ನೀರು ನಿಲ್ಲದಂತೆ ನೋಡಿಕೊಳ್ಳಿ.", "ಸೊಳ್ಳೆ ನಿವಾರಕ, ಪರದೆ ಮತ್ತು ಮೈ ಮುಚ್ಚುವ ಬಟ್ಟೆ ಬಳಸಿ."],
            "treatment_approaches": ["ತ್ವರಿತ ರಕ್ತ ಪರೀಕ್ಷೆ (NS1/IgM, CBC ಪ್ಲೇಟ್‌ಲೆಟ್ ನಿಗಾ).", "ಸಾಕಷ್ಟು ದ್ರವ, ವಿಶ್ರಾಂತಿ ಮತ್ತು ವೈದ್ಯರ ಮಾರ್ಗದರ್ಶನ (ರಕ್ತಸ್ರಾವದ ಅಪಾಯದಿಂದ Ibuprofen/Aspirin ಸ್ವಯಂ ಸೇವಿಸಬೇಡಿ)."],
            "when_to_seek_attention": ["ಎಚ್ಚರಿಕೆ ಚಿಹ್ನೆಗಳು: ತೀವ್ರ ಹೊಟ್ಟೆ ನೋವು, ನಿರಂತರ ವಾಂತಿ, ವಸಡು/ಮೂಗಿನಿಂದ ರಕ್ತಸ್ರಾವ, ತೀವ್ರ ಚಡಪಡಿಕೆ ಅಥವಾ ಪ್ಲೇಟ್‌ಲೆಟ್ ಕುಸಿತ—ತಕ್ಷಣ ಆಸ್ಪತ್ರೆಗೆ ದಾಖಲಾಗಿ."],
        },
        "hi": {
            "name": "डेंगू बुखार (Dengue Fever)",
            "overview": "डेंगू Aedes मच्छरों के काटने से फैलने वाला एक वायरल बुखार है।",
            "causes": ["Aedes मच्छर के काटने से फैलने वाला डेंगू वायरस।"],
            "symptoms": ["अचानक तेज बुखार", "तेज सिरदर्द और आंखों के पीछे दर्द", "तेज मांसपेशी और जोड़ों का दर्द", "मतली, थकान और हल्के चकत्ते"],
            "risk_factors": ["मानसून में डेंगू प्रभावित क्षेत्रों में रहना", "घर के आसपास जमा पानी"],
            "prevention": ["घर के आसपास पानी जमा न होने दें।", "मच्छर भगाने वाली क्रीम, जाली और पूरे कपड़े पहनें।"],
            "treatment_approaches": ["समय पर जांच (NS1/IgM, CBC प्लेटलेट मॉनिटरिंग)।", "पर्याप्त तरल, आराम और डॉक्टर की देखरेख (ब्लीडिंग के खतरे के कारण Ibuprofen/Aspirin खुद न लें)।"],
            "when_to_seek_attention": ["चेतावनी संकेत: तेज पेट दर्द, लगातार उल्टी, मसूड़ों/नाक से खून, अत्यधिक बेचैनी या प्लेटलेट्स में अचानक गिरावट—तुरंत अस्पताल जाएं।"],
        },
        "hinglish": {
            "name": "Dengue Fever",
            "overview": "Dengue Aedes machhar ke kaatne se failne wala viral fever hai.",
            "causes": ["Aedes mosquito bite se failne wala dengue virus."],
            "symptoms": ["Achanak tez bukhar", "Tez sir dard aur aankhon ke peeche dard", "Tez body aur joint pain", "Matli, thakan aur mild rash"],
            "risk_factors": ["Monsoon season aur ghar ke aas-paas jama paani"],
            "prevention": ["Jama paani hataayein.", "Mosquito repellent aur full-sleeve kapde use karein."],
            "treatment_approaches": ["Jaldi medical test (NS1/IgM, CBC platelet check).", "Hydration, aaram aur doctor guidance (bleeding risk ke karan Ibuprofen/Aspirin khud na lein)."],
            "when_to_seek_attention": ["Warning signs: tez pet dard, lagatar ulti, masoodon/naak se khoon ya platelets ka achanak girna—turant hospital jayein."],
        },
    },
    "allergic_rhinitis": {
        "kn": {
            "name": "ಅಲರ್ಜಿ ನೆಗಡಿ (Allergic Rhinitis)",
            "overview": "ಪರಾಗ, ಧೂಳು ಅಥವಾ ಸಾಕುಪ್ರಾಣಿಗಳ ಕೂದಲಿನಂತಹ ಅಲರ್ಜಿಕಾರಕಗಳಿಗೆ ಪ್ರತಿರಕ್ಷಣಾ ಪ್ರತಿಕ್ರಿಯೆಯಿಂದ ಮೂಗು ಮತ್ತು ಕಣ್ಣಿನಲ್ಲಿ ಕಿರಿಕಿರಿ ಉಂಟಾಗುತ್ತದೆ.",
            "causes": ["ಅಲರ್ಜಿಕಾರಕಗಳನ್ನು ಉಸಿರಾಡಿದಾಗ ಹಿಸ್ಟಮೈನ್ ಬಿಡುಗಡೆಯಾಗುವುದು."],
            "symptoms": ["ಪದೇ ಪದೇ ಸೀನುವಿಕೆ ಮತ್ತು ನೀರಿನಂತಹ ನೆಗಡಿ", "ಮೂಗು, ಕಣ್ಣು ಅಥವಾ ಗಂಟಲು ತುರಿಕೆ", "ಮೂಗು ಕಟ್ಟುವುದು ಮತ್ತು ಸೌಮ್ಯ ಆಯಾಸ"],
            "risk_factors": ["ಅಲರ್ಜಿ, ಎಕ್ಸಿಮಾ ಅಥವಾ ಅಸ್ತಮಾ ಇತಿಹಾಸ"],
            "prevention": ["ಹಾಸಿಗೆ ಬಟ್ಟೆಗಳನ್ನು ಬಿಸಿ ನೀರಿನಲ್ಲಿ ತೊಳೆಯಿರಿ ಮತ್ತು ಒಳಾಂಗಣ ಧೂಳು ಕಡಿಮೆ ಮಾಡಿ."],
            "treatment_approaches": ["ಅಲರ್ಜಿಕಾರಕಗಳಿಂದ ದೂರವಿರುವುದು ಮತ್ತು ಸಲೈನ್ ನೇಸಲ್ ಸ್ಪ್ರೇ.", "ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ಆಂಟಿಹಿಸ್ಟಮೈನ್ ಅಥವಾ ನೇಸಲ್ ಸ್ಪ್ರೇ."],
            "when_to_seek_attention": ["ಉಸಿರಾಟದ ಶಿಳ್ಳೆ ಶಬ್ದ, ಮುಖದ ಊತ ಅಥವಾ ದೀರ್ಘಕಾಲದ ಸೈನಸ್ ಸೋಂಕು ಕಾಣಿಸಿಕೊಂಡರೆ."],
        },
        "hi": {
            "name": "एलर्जिक राइनाइटिस (Allergic Rhinitis)",
            "overview": "पराग, धूल या पालतू जानवरों की रूसी जैसे एलर्जन के प्रति प्रतिरक्षा प्रतिक्रिया के कारण नाक और आंखों में जलन होती है।",
            "causes": ["वायुजनित एलर्जन के संपर्क से हिस्टामाइन का निकलना।"],
            "symptoms": ["बार-बार छींक और पतला पानी जैसा जुकाम", "नाक, आंखों या तालू में खुजली", "नाक बंद होना और हल्की थकान"],
            "risk_factors": ["एलर्जी, एक्जिमा या अस्थमा का व्यक्तिगत या पारिवारिक इतिहास"],
            "prevention": ["बिस्तर की चादर गर्म पानी से धोएं और घर में धूल कम रखें।"],
            "treatment_approaches": ["एलर्जन से बचाव और सलाइन नेज़ल रिंस।", "डॉक्टर की सलाह से एंटीहिस्टामाइन या नेज़ल स्प्रे।"],
            "when_to_seek_attention": ["यदि सांस में घरघराहट, चेहरे पर सूजन या बार-बार साइनस संक्रमण हो।"],
        },
        "hinglish": {
            "name": "Allergic Rhinitis (Nasal Allergy)",
            "overview": "Dhool, pollen ya pet dander jaise allergens se naak aur aankhon me hone wali allergy ko allergic rhinitis kehte hain.",
            "causes": ["Airborne allergens se histamine release hona."],
            "symptoms": ["Baar-baar chheenk aur paani jaisa zukam", "Naak aur aankhon me khujli", "Band naak aur halki thakan"],
            "risk_factors": ["Allergy, eczema ya asthma ki history"],
            "prevention": ["Bedding garam paani me dhoyein aur dhool se bachein."],
            "treatment_approaches": ["Allergen avoidance, saline nasal rinse aur doctor-advised antihistamine."],
            "when_to_seek_attention": ["Agar wheezing, face swelling ya chronic sinus infection ho."],
        },
    },
    "eczema": {
        "kn": {
            "name": "ಎಕ್ಸಿಮಾ (Eczema / Atopic Dermatitis)",
            "overview": "ಎಕ್ಸಿಮಾ ಎಂಬುದು ಸಾಂಕ್ರಾಮಿಕವಲ್ಲದ ಚರ್ಮದ ಉರಿಯೂತದ ಸ್ಥಿತಿಯಾಗಿದ್ದು, ಒಣ, ತುರಿಕೆ ಮತ್ತು ಕೆಂಪು ಚರ್ಮದ ಕಲೆಗಳನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ.",
            "causes": ["ಚರ್ಮದ ತೇವಾಂಶ ತಡೆಗೋಡೆ ದುರ್ಬಲಗೊಳ್ಳುವುದು, ಪ್ರತಿರಕ್ಷಣಾ ಸೂಕ್ಷ್ಮತೆ ಮತ್ತು ಪ್ರಚೋದಕಗಳು."],
            "symptoms": ["ಒಣ, ಸೂಕ್ಷ್ಮ ಮತ್ತು ತುರಿಕೆ ಚರ್ಮ", "ಕೆಂಪು ಅಥವಾ ಒರಟಾದ ಕಲೆಗಳು (ಮೊಣಕೈ, ಮೊಣಕಾಲು, ಕೈ ಅಥವಾ ಕುತ್ತಿಗೆ)", "ಕೆರೆದಾಗ ಸಣ್ಣ ಗುಳ್ಳೆಗಳು"],
            "risk_factors": ["ಎಕ್ಸಿಮಾ, ಅಸ್ತಮಾ ಅಥವಾ ಅಲರ್ಜಿ ಇತಿಹಾಸ", "ಕಠಿಣ ಸಾಬೂನು, ಒಣ ಚಳಿಗಾಲದ ಗಾಳಿ ಅಥವಾ ಸುಗಂಧ ದ್ರವ್ಯಗಳು"],
            "prevention": ["ಬೆಚ್ಚಗಿನ ಸ್ನಾನದ ನಂತರ ಸುಗಂಧರಹಿತ ಮಾಯಿಶ್ಚರೈಸರ್ ಹಚ್ಚಿ.", "ಮೃದು ಕ್ಲೆನ್ಸರ್ ಮತ್ತು ಹತ್ತಿ ಬಟ್ಟೆ ಬಳಸಿ."],
            "treatment_approaches": ["ದೈನಂದಿನ ಮಾಯಿಶ್ಚರೈಸೇಶನ್ ಮತ್ತು ಪ್ರಚೋದಕಗಳಿಂದ ದೂರವಿರುವುದು.", "ಚರ್ಮರೋಗ ತಜ್ಞರ ಸಲಹೆಯಂತೆ ಕ್ರೀಮ್‌ಗಳು."],
            "when_to_seek_attention": ["ಚರ್ಮದ ಸೋಂಕಿನ ಲಕ್ಷಣಗಳು (ಹಳದಿ ಪದರ, ಕೀವು, ಬಿಸಿ ಊತ ಅಥವಾ ಜ್ವರ) ಅಥವಾ ನಿದ್ರೆಗೆ ತೊಂದರೆಯಾಗುವ ತುರಿಕೆ."],
        },
        "hi": {
            "name": "एक्जिमा (Eczema / Atopic Dermatitis)",
            "overview": "एक्जिमा एक गैर-संक्रामक त्वचा स्थिति है जिसमें त्वचा रूखी, खुजलीदार और लाल हो जाती है।",
            "causes": ["त्वचा की नमी परत कमजोर होना, प्रतिरक्षा संवेदनशीलता और बाहरी ट्रिगर।"],
            "symptoms": ["रूखी और खुजलीदार त्वचा", "लाल या सूजे हुए धब्बे (कोहनी, घुटने, हाथ या गर्दन पर)", "खुजलाने पर छोटे दाने"],
            "risk_factors": ["एक्जिमा, अस्थमा या एलर्जी का इतिहास", "कठोर साबुन, शुष्क हवा या खुशबूदार उत्पाद"],
            "prevention": ["गुनगुने स्नान के तुरंत बाद खुशबू-रहित मॉइस्चराइजर लगाएं।", "सौम्य क्लींजर और सूती कपड़े पहनें।"],
            "treatment_approaches": ["नियमित मॉइस्चराइजेशन और ट्रिगर से बचाव।", "त्वचा विशेषज्ञ की सलाह से क्रीम।"],
            "when_to_seek_attention": ["त्वचा संक्रमण के संकेत (पीली पपड़ी, मवाद, गर्मी या बुखार) या नींद खराब करने वाली खुजली।"],
        },
        "hinglish": {
            "name": "Eczema (Atopic Dermatitis)",
            "overview": "Eczema ek non-contagious skin condition hai jisme dry, itchy aur red patches ho jaate hain.",
            "causes": ["Weak skin moisture barrier, immune sensitivity aur environmental irritants."],
            "symptoms": ["Dry aur itchy skin", "Red/inflamed patches (elbow, knee, haath ya gardan par)", "Khujlane par chhote bumps"],
            "risk_factors": ["Eczema, asthma ya allergy history", "Harsh soaps, dry winter air ya fragrances"],
            "prevention": ["Nahane ke baad fragrance-free moisturizer lagayein.", "Mild cleanser aur soft cotton kapde pehnein."],
            "treatment_approaches": ["Daily moisturization, trigger avoidance aur dermatologist-guided creams."],
            "when_to_seek_attention": ["Skin infection signs (yellow crusting, pus, bukhar) ya neend disturb karne wali khujli."],
        },
    },
}


def localize_medicine(med: Dict[str, Any], lang: str) -> Dict[str, Any]:
    l = normalize_lang(lang)
    disclaimer = MEDICINE_DISCLAIMER.get(l, MEDICINE_DISCLAIMER["en"])
    if l == "en":
        return {**med, "disclaimer": disclaimer}
    tr = MEDICINE_TRANSLATIONS.get(med["id"], {}).get(l)
    cat = MEDICINE_CATEGORY_LABELS.get(med["category"], {}).get(l, med["category"])
    if tr:
        return {
            **med,
            "category": cat,
            "general_uses": tr.get("general_uses", med["general_uses"]),
            "common_side_effects": tr.get("common_side_effects", med["common_side_effects"]),
            "precautions": tr.get("precautions", med["precautions"]),
            "important_interactions": tr.get("important_interactions", med["important_interactions"]),
            "when_to_consult_doctor": tr.get("when_to_consult_doctor", med["when_to_consult_doctor"]),
            "disclaimer": disclaimer,
        }
    return {**med, "category": cat, "disclaimer": disclaimer}


def localize_disease(dis: Dict[str, Any], lang: str) -> Dict[str, Any]:
    l = normalize_lang(lang)
    if l == "en":
        return dis
    tr = DISEASE_TRANSLATIONS.get(dis["id"], {}).get(l)
    cat = DISEASE_CATEGORY_LABELS.get(dis["category"], {}).get(l, dis["category"])
    if tr:
        return {
            **dis,
            "name": tr.get("name", dis["name"]),
            "category": cat,
            "overview": tr.get("overview", dis["overview"]),
            "causes": tr.get("causes", dis["causes"]),
            "symptoms": tr.get("symptoms", dis["symptoms"]),
            "risk_factors": tr.get("risk_factors", dis["risk_factors"]),
            "prevention": tr.get("prevention", dis["prevention"]),
            "treatment_approaches": tr.get("treatment_approaches", dis["treatment_approaches"]),
            "when_to_seek_attention": tr.get("when_to_seek_attention", dis["when_to_seek_attention"]),
        }
    return {**dis, "category": cat}


# ---------------------------------------------------------------------------
# 10. Medical Report Localization (preserves exact numeric values & units!)
# ---------------------------------------------------------------------------
REPORT_DISCLAIMER_I18N = {
    "en": "This automated report summary is for educational understanding only and does NOT replace a licensed doctor's or pathologist's clinical evaluation. Always review your full lab report with your physician.",
    "kn": "ಈ ಸ್ವಯಂಚಾಲಿತ ವರದಿ ಸಾರಾಂಶವು ಶೈಕ್ಷಣಿಕ ತಿಳುವಳಿಕೆಗಾಗಿ ಮಾತ್ರ; ಇದು ಅರ್ಹ ವೈದ್ಯರ ಅಥವಾ ಪ್ಯಾಥಾಲಜಿಸ್ಟ್ ಅವರ ತಪಾಸಣೆಗೆ ಪರ್ಯಾಯವಲ್ಲ. ನಿಮ್ಮ ಸಂಪೂರ್ಣ ವರದಿಯನ್ನು ವೈದ್ಯರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
    "hi": "यह स्वचालित रिपोर्ट सारांश केवल शैक्षिक जानकारी के लिए है और किसी योग्य डॉक्टर या पैथोलॉजिस्ट के मूल्यांकन का विकल्प नहीं है। कृपया अपनी पूरी रिपोर्ट डॉक्टर को दिखाएं।",
    "hinglish": "Yeh automated report summary sirf educational samajh ke liye hai aur doctor ya pathologist ke evaluation ka replacement nahi hai. Apni poori report doctor ko zaroor dikhayein.",
}

REPORT_SUMMARY_TEMPLATES = {
    "with_abnormal": {
        "en": "Analyzed {filename} ({file_type}{pages_part}). Identified {total} laboratory marker(s), including {abnormal} flagged outside reference range.",
        "kn": "{filename} ({file_type}{pages_part}) ವಿಶ್ಲೇಷಿಸಲಾಗಿದೆ. ಒಟ್ಟು {total} ಲ್ಯಾಬ್ ಪರೀಕ್ಷಾ ಮೌಲ್ಯಗಳನ್ನು ಗುರುತಿಸಲಾಗಿದೆ; ಅವುಗಳಲ್ಲಿ {abnormal} ಸಾಮಾನ್ಯ ಮಿತಿಗಿಂತ ಹೊರಗಿವೆ.",
        "hi": "{filename} ({file_type}{pages_part}) का विश्लेषण पूरा हुआ। कुल {total} लैब पैरामीटर पहचाने गए, जिनमें से {abnormal} सामान्य सीमा से बाहर हैं।",
        "hinglish": "{filename} ({file_type}{pages_part}) analyze ho gayi hai. Total {total} lab marker(s) mile, jinmein se {abnormal} reference range ke bahar hain.",
    },
    "all_normal": {
        "en": "Analyzed {filename} ({file_type}{pages_part}). Identified {total} laboratory marker(s), all within reference limits.",
        "kn": "{filename} ({file_type}{pages_part}) ವಿಶ್ಲೇಷಿಸಲಾಗಿದೆ. ಒಟ್ಟು {total} ಲ್ಯಾಬ್ ಪರೀಕ್ಷಾ ಮೌಲ್ಯಗಳನ್ನು ಗುರುತಿಸಲಾಗಿದೆ; ಎಲ್ಲವೂ ಸಾಮಾನ್ಯ ಮಿತಿಯೊಳಗಿವೆ.",
        "hi": "{filename} ({file_type}{pages_part}) का विश्लेषण पूरा हुआ। कुल {total} लैब पैरामीटर पहचाने गए और सभी सामान्य सीमा के भीतर हैं।",
        "hinglish": "{filename} ({file_type}{pages_part}) analyze ho gayi hai. Total {total} lab marker(s) mile aur sabhi reference limits ke andar hain.",
    },
    "text_no_markers": {
        "en": "Text was extracted from {filename} ({file_type}), though standard numeric lab markers were not matched automatically. You can paste key values in the optional notes box for instant comparison.",
        "kn": "{filename} ({file_type}) ನಿಂದ ಪಠ್ಯವನ್ನು ಪಡೆಯಲಾಗಿದೆ, ಆದರೆ ಪ್ರಮಾಣಿತ ಲ್ಯಾಬ್ ಮೌಲ್ಯಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಯಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಕೆಳಗಿನ ಟಿಪ್ಪಣಿ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.",
        "hi": "{filename} ({file_type}) से टेक्स्ट प्राप्त हुआ, लेकिन मानक लैब मान अपने आप नहीं पहचाने जा सके। कृपया वैकल्पिक नोट्स बॉक्स में मुख्य मान दर्ज करें।",
        "hinglish": "{filename} ({file_type}) se text extract hua, par standard lab values automatically match nahi hue. Aap optional notes box me values paste kar sakte hain.",
    },
    "no_text": {
        "en": "Received {filename} ({file_type}), but readable lab text could not be extracted automatically—please upload a clearer copy or enter key values in the optional notes box.",
        "kn": "{filename} ({file_type}) ಸ್ವೀಕರಿಸಲಾಗಿದೆ, ಆದರೆ ಸ್ಪಷ್ಟ ಲ್ಯಾಬ್ ಪಠ್ಯವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಓದಲಾಗಲಿಲ್ಲ—ದಯವಿಟ್ಟು ಸ್ಪಷ್ಟ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಅಥವಾ ಟಿಪ್ಪಣಿ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.",
        "hi": "{filename} ({file_type}) प्राप्त हुई, लेकिन पठनीय लैब टेक्स्ट स्वतः नहीं निकाला जा सका—कृपया स्पष्ट प्रति अपलोड करें या वैकल्पिक नोट्स बॉक्स में मान दर्ज करें।",
        "hinglish": "{filename} ({file_type}) mil gayi hai, par readable lab text extract nahi ho saka—please clear copy upload karein ya optional notes box me values likhein.",
    },
}

REPORT_TEST_STATUS_EXPLANATIONS = {
    "Normal": {
        "kn": "ಸಾಮಾನ್ಯ ವಯಸ್ಕ ಉಲ್ಲೇಖ ಮಿತಿಯೊಳಗಿದೆ.",
        "hi": "सामान्य वयस्क संदर्भ सीमा के भीतर है।",
        "hinglish": "Standard adult reference range ke andar hai.",
    },
    "Low": {
        "kn": "ಸಾಮಾನ್ಯ ಉಲ್ಲೇಖ ಮಿತಿಗಿಂತ ಕಡಿಮೆಯಿದೆ; ದಯವಿಟ್ಟು ವೈದ್ಯರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
        "hi": "सामान्य संदर्भ सीमा से कम है; कृपया डॉक्टर से परामर्श लें।",
        "hinglish": "Reference range se kam hai; kripya doctor ke saath review karein.",
    },
    "High": {
        "kn": "ಸಾಮಾನ್ಯ ಉಲ್ಲೇಖ ಮಿತಿಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ; ದಯವಿಟ್ಟು ವೈದ್ಯರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
        "hi": "सामान्य संदर्भ सीमा से अधिक है; कृपया डॉक्टर से परामर्श लें।",
        "hinglish": "Reference range se zyada hai; kripya doctor ke saath review karein.",
    },
    "Borderline": {
        "kn": "ಗಡಿರೇಖೆಯ (Borderline) ಮಟ್ಟದಲ್ಲಿದೆ; ವೈದ್ಯರ ಸಲಹೆಯಂತೆ ಅನುಸರಣೆ ಮಾಡಿ.",
        "hi": "बॉर्डरलाइन स्तर पर है; डॉक्टर की सलाह से फॉलो-अप करें।",
        "hinglish": "Borderline range mein hai; doctor se follow-up discuss karein.",
    },
    "Unavailable": {
        "kn": "ಉಲ್ಲೇಖ ಮಿತಿ ಲಭ್ಯವಿಲ್ಲ; ದಯವಿಟ್ಟು ವೈದ್ಯರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.",
        "hi": "संदर्भ सीमा उपलब्ध नहीं है; कृपया डॉक्टर से जांच कराएं।",
        "hinglish": "Reference range available nahi hai; doctor ke saath review karein.",
    },
}

REPORT_NOTES_I18N = {
    "pdf_processed": {
        "en": "Processed {pages}-page PDF ({details}).",
        "kn": "{pages} ಪುಟಗಳ PDF ವಿಶ್ಲೇಷಿಸಲಾಗಿದೆ ({details}).",
        "hi": "{pages} पृष्ठों की PDF संसाधित की गई ({details})।",
        "hinglish": "{pages}-page PDF process ho gayi ({details}).",
    },
    "pdf_no_text": {
        "en": "No readable lab text was detected automatically—please upload a clearer scan or paste key values in the optional notes box.",
        "kn": "ಸ್ಪಷ್ಟ ಲ್ಯಾಬ್ ಪಠ್ಯ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಯಾಗಲಿಲ್ಲ—ದಯವಿಟ್ಟು ಸ್ಪಷ್ಟ ಸ್ಕ್ಯಾನ್ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಅಥವಾ ಟಿಪ್ಪಣಿ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.",
        "hi": "पठनीय लैब टेक्स्ट स्वतः नहीं पहचाना गया—कृपया स्पष्ट स्कैन अपलोड करें या वैकल्पिक नोट्स बॉक्स में मुख्य मान दर्ज करें।",
        "hinglish": "Readable lab text automatically detect nahi hua—please clear scan upload karein ya optional notes box me values likhein.",
    },
    "img_ocr_ok": {
        "en": "Extracted text automatically from {file_type} image ({dim}) using {engine}.{blur}",
        "kn": "{file_type} ಚಿತ್ರದಿಂದ ({dim}) {engine} ಬಳಸಿ ಪಠ್ಯವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪಡೆಯಲಾಗಿದೆ.{blur}",
        "hi": "{file_type} छवि ({dim}) से {engine} द्वारा टेक्स्ट स्वतः निकाला गया।{blur}",
        "hinglish": "{file_type} image ({dim}) se {engine} ke zariye text automatically extract kiya gaya.{blur}",
    },
    "img_ocr_empty": {
        "en": "Scanned {file_type} image ({dim}) with {engine}, but no clear text was detected.{blur} Try a sharper photo or enter key lab values in the optional notes box.",
        "kn": "{file_type} ಚಿತ್ರವನ್ನು ({dim}) {engine} ಮೂಲಕ ಸ್ಕ್ಯಾನ್ ಮಾಡಲಾಗಿದೆ, ಆದರೆ ಸ್ಪಷ್ಟ ಪಠ್ಯ ಕಂಡುಬಂದಿಲ್ಲ.{blur} ಸ್ಪಷ್ಟ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಅಥವಾ ಟಿಪ್ಪಣಿ ಪೆಟ್ಟಿಗೆಯಲ್ಲಿ ಮೌಲ್ಯಗಳನ್ನು ನಮೂದಿಸಿ.",
        "hi": "{file_type} छवि ({dim}) को {engine} से स्कैन किया गया, लेकिन स्पष्ट टेक्स्ट नहीं मिला।{blur} स्पष्ट फोटो अपलोड करें या वैकल्पिक नोट्स बॉक्स में मान दर्ज करें।",
        "hinglish": "{file_type} image ({dim}) ko {engine} se scan kiya gaya, par clear text nahi mila.{blur} Clear photo upload karein ya optional notes box me lab values likhein.",
    },
    "img_blur": {
        "en": " Image sharpness appears low (potentially blurry), which can reduce OCR accuracy.",
        "kn": " ಚಿತ್ರವು ಸ್ವಲ್ಪ ಮಸುಕಾಗಿರುವಂತೆ ಕಾಣುತ್ತಿದೆ, ಇದರಿಂದ OCR ನಿಖರತೆ ಕಡಿಮೆಯಾಗಬಹುದು.",
        "hi": " छवि धुंधली प्रतीत होती है, जिससे OCR की सटीकता कम हो सकती है।",
        "hinglish": " Image thodi blurry lag rahi hai, jisse OCR accuracy kam ho sakti hai.",
    },
    "finding_abnormal": {
        "en": "{count} value(s) outside reference range: {names}.",
        "kn": "{count} ಮೌಲ್ಯ(ಗಳು) ಸಾಮಾನ್ಯ ಮಿತಿಗಿಂತ ಹೊರಗಿವೆ: {names}.",
        "hi": "{count} मान सामान्य सीमा से बाहर हैं: {names}।",
        "hinglish": "{count} value(s) reference range se bahar hain: {names}.",
    },
    "finding_all_normal": {
        "en": "All extracted lab parameters fall within reference ranges.",
        "kn": "ಪತ್ತೆಯಾದ ಎಲ್ಲಾ ಲ್ಯಾಬ್ ಮೌಲ್ಯಗಳು ಸಾಮಾನ್ಯ ಮಿತಿಯೊಳಗಿವೆ.",
        "hi": "निकाले गए सभी लैब मान सामान्य संदर्भ सीमा के भीतर हैं।",
        "hinglish": "Sabhi extracted lab parameters reference range ke andar hain.",
    },
    "finding_total": {
        "en": "Total recognized lab parameters parsed: {total}.",
        "kn": "ಒಟ್ಟು ಗುರುತಿಸಲಾದ ಲ್ಯಾಬ್ ಪರೀಕ್ಷೆಗಳು: {total}.",
        "hi": "कुल पहचाने गए लैब पैरामीटर: {total}।",
        "hinglish": "Total recognized lab parameters: {total}.",
    },
    "finding_no_markers": {
        "en": "Readable text found, but no recognized numeric lab values were detected.",
        "kn": "ಪಠ್ಯ ಕಂಡುಬಂದಿದೆ, ಆದರೆ ಪ್ರಮಾಣಿತ ಸಂಖ್ಯಾತ್ಮಕ ಲ್ಯಾಬ್ ಮೌಲ್ಯಗಳು ಪತ್ತೆಯಾಗಲಿಲ್ಲ.",
        "hi": "टेक्स्ट मिला, लेकिन मानक संख्यात्मक लैब मान पहचाने नहीं गए।",
        "hinglish": "Text mila, par recognized numeric lab values detect nahi hue.",
    },
    "finding_no_text": {
        "en": "No text extracted automatically. Use the manual notes option to analyze specific lab values.",
        "kn": "ಪಠ್ಯ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಯಾಗಲಿಲ್ಲ. ನಿರ್ದಿಷ್ಟ ಲ್ಯಾಬ್ ಮೌಲ್ಯಗಳನ್ನು ವಿಶ್ಲೇಷಿಸಲು ಟಿಪ್ಪಣಿ ಆಯ್ಕೆಯನ್ನು ಬಳಸಿ.",
        "hi": "टेक्स्ट स्वतः नहीं निकाला जा सका। विशिष्ट लैब मानों के विश्लेषण के लिए नोट्स विकल्प का उपयोग करें।",
        "hinglish": "Text automatically extract nahi hua. Specific lab values analyze karne ke liye manual notes option use karein.",
    },
    "upload_user_msg": {
        "en": "Uploaded medical report: {filename}",
        "kn": "ವೈದ್ಯಕೀಯ ವರದಿ ಅಪ್‌ಲೋಡ್ ಮಾಡಲಾಗಿದೆ: {filename}",
        "hi": "मेडिकल रिपोर्ट अपलोड की गई: {filename}",
        "hinglish": "Medical report upload ki gayi: {filename}",
    },
}
