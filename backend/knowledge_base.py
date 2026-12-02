"""
Clinical Knowledge Base for AI HealthMate.
Provides multilingual symptom recognition (English, Kannada, Hindi, Hinglish),
symptom relationships, condition profiles, emergency triage rules,
follow-up questions, medicine information, disease hub entries, and lab ranges.
"""

SYMPTOM_CATALOG = [
    {
        "id": "headache",
        "label": "Headache",
        "category": "Neurological",
        "synonyms": [
            "headache", "head pain", "head ache", "throbbing head", "migraine",
            "ತಲೆನೋವು", "ತಲೆ ನೋವು", "सिरदर्द", "सिर दर्द", "सर दर्द",
            "sir dard", "sar dard", "sirdard", "matha dard"
        ],
    },
    {
        "id": "fever",
        "label": "Fever",
        "category": "Systemic",
        "synonyms": [
            "fever", "high temperature", "feverish", "chills", "pyrexia", "running a temp",
            "ಜ್ವರ", "ಚಳಿ ಜ್ವರ", "बुखार", "तेज बुखार", "ज्वर",
            "bukhar", "bukhaar", "tap", "tez bukhar"
        ],
    },
    {
        "id": "cough",
        "label": "Cough",
        "category": "Respiratory",
        "synonyms": [
            "cough", "coughing", "dry cough", "wet cough", "persistent cough",
            "ಕೆಮ್ಮು", "ಒಣ ಕೆಮ್ಮು", "खांसी", "सूखी खांसी", "कफ",
            "khansi", "khaansi", "khasi"
        ],
    },
    {
        "id": "sore_throat",
        "label": "Sore Throat",
        "category": "Respiratory",
        "synonyms": [
            "sore throat", "throat pain", "scratchy throat", "painful swallowing", "throat irritation",
            "ಗಂಟಲು ನೋವು", "ಗಂಟಲು ಕೆರೆತ", "गले में खराश", "गले में दर्द", "गला दर्द",
            "gale me dard", "gale mein dard", "gale me kharash", "gala kharab", "gala dard"
        ],
    },
    {
        "id": "runny_nose",
        "label": "Runny or Stuffy Nose",
        "category": "Respiratory",
        "synonyms": [
            "runny nose", "stuffy nose", "nasal congestion", "blocked nose", "sneezing", "cold",
            "ನೆಗಡಿ", "ಮೂಗು ಕಟ್ಟುವುದು", "सिर जुकाम", "जुकाम", "नाक बहना", "छींक",
            "zukam", "jukam", "naak behna", "sardi", "chheenk"
        ],
    },
    {
        "id": "shortness_of_breath",
        "label": "Shortness of Breath",
        "category": "Respiratory",
        "synonyms": [
            "shortness of breath", "difficulty breathing", "breathless", "cant breathe",
            "can't breathe", "hard to breathe", "wheezing", "gasping", "dyspnea",
            "ಉಸಿರಾಟದ ತೊಂದರೆ", "ಉಸಿರುಗಟ್ಟುವಿಕೆ", "ಉಸಿರಾಡಲು ಕಷ್ಟ",
            "सांस लेने में तकलीफ", "सांस लेने में दिक्कत", "सांस फूलना", "सांस फूलने", "सांस फूल रही", "दम घुटना",
            "saans phoolna", "saans phoolne", "saans phool rahi", "saans lene me dikkat", "sans phulna", "breathing problem"
        ],
    },
    {
        "id": "chest_pain",
        "label": "Chest Pain",
        "category": "Cardiovascular",
        "synonyms": [
            "chest pain", "chest tightness", "chest pressure", "chest heaviness", "pain in chest",
            "ಎದೆ ನೋವು", "ಎದೆ ಭಾರ", "सीने में दर्द", "छाती में दर्द", "सीने में जकड़न",
            "seene me dard", "chhati me dard", "chest me dard", "seene mein dard"
        ],
    },
    {
        "id": "stomach_pain",
        "label": "Stomach / Abdominal Pain",
        "category": "Gastrointestinal",
        "synonyms": [
            "stomach pain", "abdominal pain", "belly pain", "stomach ache", "stomachache",
            "tummy ache", "cramps", "abdominal cramps", "epigastric pain",
            "ಹೊಟ್ಟೆ ನೋವು", "ಉದರ ನೋವು", "पेट दर्द", "पेट में दर्द", "पेट मरोड़",
            "pet dard", "pet me dard", "pet mein dard", "pait dard"
        ],
    },
    {
        "id": "nausea",
        "label": "Nausea",
        "category": "Gastrointestinal",
        "synonyms": [
            "nausea", "nauseous", "feel like vomiting", "queasy", "sick to my stomach",
            "ವಾಕರಿಕೆ", "ओकाई", "मतली", "जी मिचलाना",
            "ji michlana", "matli", "ulti jaisa"
        ],
    },
    {
        "id": "vomiting",
        "label": "Vomiting",
        "category": "Gastrointestinal",
        "synonyms": [
            "vomiting", "vomit", "throwing up", "puking", "threw up",
            "ವಾಂತಿ", "उल्टी", "उल्टियां",
            "ulti", "ultiya", "vomiting ho rahi"
        ],
    },
    {
        "id": "diarrhea",
        "label": "Diarrhea / Loose Stools",
        "category": "Gastrointestinal",
        "synonyms": [
            "diarrhea", "diarrhoea", "loose motion", "loose stools", "watery stool",
            "ಭೇದಿ", "ಅತಿಸಾರ", "दस्त", "पतले दस्त",
            "dast", "loose motion", "pet kharab"
        ],
    },
    {
        "id": "acidity",
        "label": "Heartburn / Acidity",
        "category": "Gastrointestinal",
        "synonyms": [
            "acidity", "heartburn", "acid reflux", "burning in chest", "indigestion", "bloating", "gas",
            "ಆಮ್ಲೀಯತೆ", "ಎದೆ ಉರಿ", "एसिडिटी", "सीने में जलन", "गैस", "बदहजमी",
            "acidity", "jalan", "gas ban rahi", "pet phoolna"
        ],
    },
    {
        "id": "fatigue",
        "label": "Fatigue / Weakness",
        "category": "Systemic",
        "synonyms": [
            "tired", "fatigue", "exhausted", "weakness", "weak", "low energy", "lethargic", "drained",
            "ಆಯಾಸ", "ಸುಸ್ತು", "ದೌರ್ಬಲ್ಯ", "थकान", "कमजोरी", "सुस्ती",
            "thakan", "thakaan", "kamzori", "kamjori", "susti"
        ],
    },
    {
        "id": "dizziness",
        "label": "Dizziness / Lightheadedness",
        "category": "Neurological",
        "synonyms": [
            "dizzy", "dizziness", "lightheaded", "vertigo", "spinning", "room spinning", "faint feeling",
            "ತಲೆಸುತ್ತು", "ತಲೆ ತಿರುಗುವುದು", "चक्कर", "चक्कर आना", "सिर घूमना",
            "chakkar", "chakkar aa rahe", "sir ghoomna"
        ],
    },
    {
        "id": "body_ache",
        "label": "Body / Muscle Aches",
        "category": "Musculoskeletal",
        "synonyms": [
            "body ache", "body pain", "muscle pain", "muscle ache", "joint pain", "myalgia", "aches",
            "ಮೈಕೈ ನೋವು", "ಕೀಲು ನೋವು", "बदन दर्द", "शरीर दर्द", "जोड़ों में दर्द",
            "badan dard", "body pain", "jodon me dard", "hath pair dard"
        ],
    },
    {
        "id": "skin_rash",
        "label": "Skin Rash / Itching",
        "category": "Dermatological",
        "synonyms": [
            "rash", "skin rash", "itching", "itchy skin", "hives", "red spots", "blisters", "redness",
            "ಚರ್ಮದ ದದ್ದು", "ತುರಿಕೆ", "चकत्ते", "खुजली", "दाने",
            "khujli", "daane", "rash", "skin allergy"
        ],
    },
    {
        "id": "burning_urination",
        "label": "Burning / Painful Urination",
        "category": "Urological",
        "synonyms": [
            "burning urination", "painful urination", "burning while peeing", "frequent urination", "uti", "pain when urinating",
            "ಮೂತ್ರ ವಿಸರ್ಜನೆ ಉರಿ", "पेशाब में जलन", "बार बार पेशाब",
            "peshab me jalan", "urine jalan", "burning urine"
        ],
    },
    {
        "id": "palpitations",
        "label": "Heart Palpitations / Rapid Heartbeat",
        "category": "Cardiovascular",
        "synonyms": [
            "palpitations", "racing heart", "fast heartbeat", "heart pounding", "irregular heartbeat",
            "ಎದೆ ಬಡಿತ", "दिल की धड़कन तेज", "घबराहट",
            "dil tez dhadakna", "ghabrahat", "heart racing"
        ],
    },
    {
        "id": "sensitivity_to_light",
        "label": "Sensitivity to Light / Sound",
        "category": "Neurological",
        "synonyms": [
            "light sensitivity", "sensitive to light", "photophobia", "sound sensitivity", "blurred vision",
            "ಬೆಳಕಿಗೆ ಸೂಕ್ಷ್ಮತೆ", "रोशनी से परेशानी", "धुंधला दिखना",
            "roshni se dikkat", "dhundhla dikhna"
        ],
    },
    {
        "id": "sweating",
        "label": "Excessive / Cold Sweating",
        "category": "Systemic",
        "synonyms": [
            "cold sweat", "sweating", "heavy sweating", "night sweats", "clammy",
            "ಬೆವರು", "पसीना", "ठंडा पसीना",
            "pasina", "thanda pasina"
        ],
    },
    {
        "id": "stiff_neck",
        "label": "Stiff Neck",
        "category": "Neurological",
        "synonyms": [
            "stiff neck", "neck stiffness", "cannot bend neck", "neck rigidity",
            "ಕುತ್ತಿಗೆ ಬಿಗಿತ", "गर्दन में अकड़न", "gardan me akdan"
        ],
    },
    {
        "id": "pelvic_pain",
        "label": "Pelvic / Lower Abdominal Pain",
        "category": "Gynecological",
        "synonyms": [
            "pelvic pain", "period cramps", "menstrual pain", "missed period", "irregular periods", "lower belly pain",
            "ಋತುಚಕ್ರ ನೋವು", "पीरियड्स में दर्द", "निचले पेट में दर्द",
            "period pain", "nichle pet me dard"
        ],
    },
    {
        "id": "facial_pressure",
        "label": "Facial / Sinus Pressure",
        "category": "Respiratory",
        "synonyms": [
            "sinus pressure", "facial pain", "pain around eyes", "forehead pressure", "sinus",
            "ಸೈನಸ್", "साइनस", "चेहरे में दबाव"
        ],
    },
    {
        "id": "loss_of_appetite",
        "label": "Loss of Appetite",
        "category": "Gastrointestinal",
        "synonyms": [
            "loss of appetite", "no appetite", "not hungry", "dont feel like eating",
            "ಹಸಿವು ಇಲ್ಲದಿರುವುದು", "भूख न लगना", "bhookh nahi lag rahi"
        ],
    },
]

SYMPTOM_BY_ID = {s["id"]: s for s in SYMPTOM_CATALOG}

# Emergency triggers — override normal assessment flow immediately!
EMERGENCY_PHRASES = [
    "severe chest pain", "crushing chest pain", "chest pain radiating", "pain down left arm",
    "cannot breathe", "can't breathe", "unable to breathe", "gasping for air", "lips turning blue",
    "slurred speech", "face drooping", "facial droop", "one side numb", "arm weakness sudden",
    "unconscious", "passed out", "fainted and not waking", "seizure", "fits", "convulsions",
    "uncontrolled bleeding", "coughing up blood", "vomiting blood", "blood in vomit",
    "swollen tongue", "throat closing", "swelling of lips and throat", "anaphylaxis",
    "worst headache of my life", "thunderclap headache", "suicidal", "want to kill myself",
    "hurt myself", "overdose", "poisoning",
    # Multilingual emergency phrases
    "ತೀವ್ರ ಎದೆ ನೋವು", "ಹೆಚ್ಚಿನ ಎದೆ ನೋವು", "ಉಸಿರಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತಿಲ್ಲ", "ಪ್ರಜ್ಞೆ ತಪ್ಪಿದೆ", "ರಕ್ತ ವಾಂತಿ", "ಮೂರ್ಛೆ",
    "सीने में तेज दर्द", "तेज सीने में दर्द", "सीने में बहुत दर्द", "छाती में तेज दर्द",
    "सांस नहीं आ रही", "सांस नहीं ले पा रहा", "सांस नहीं ले पा रही", "बेहोश", "बेहोशी", "खून की उल्टी",
    "seene me tez dard", "tez seene me dard", "seene mein tez dard", "chhati me tez dard",
    "saans nahi aa rahi", "saans nahi le pa raha", "saans nahi le pa rahi", "behosh", "behoshi", "khoon ki ulti"
]

EMERGENCY_COMBINATIONS = [
    {"chest_pain", "shortness_of_breath"},
    {"chest_pain", "sweating"},
    {"chest_pain", "dizziness"},
    {"fever", "stiff_neck"},
    {"shortness_of_breath", "dizziness"},
]

# Symptom relationship graph
SYMPTOM_RELATIONSHIPS = [
    {
        "pair": {"headache", "fever"},
        "meaning": "Headache occurring together with fever often reflects systemic inflammation from a viral or bacterial infection, or dehydration.",
        "watch_for": ["Body / Muscle Aches", "Chills", "Stiff Neck", "Fatigue / Weakness"],
    },
    {
        "pair": {"headache", "nausea"},
        "meaning": "Headache paired with nausea is a classic pattern seen in migraines, dehydration, or elevated intracranial irritation.",
        "watch_for": ["Sensitivity to Light / Sound", "Dizziness / Lightheadedness", "Blurred Vision"],
    },
    {
        "pair": {"cough", "sore_throat"},
        "meaning": "Cough and sore throat together typically point to upper airway irritation or a viral respiratory infection.",
        "watch_for": ["Runny or Stuffy Nose", "Fever", "Body / Muscle Aches", "Shortness of Breath"],
    },
    {
        "pair": {"cough", "fever"},
        "meaning": "Cough accompanied by fever increases the possibility of influenza, acute bronchitis, or a lower respiratory infection.",
        "watch_for": ["Shortness of Breath", "Body / Muscle Aches", "Fatigue / Weakness", "Chest Discomfort"],
    },
    {
        "pair": {"stomach_pain", "nausea"},
        "meaning": "Abdominal pain with nausea commonly arises from gastrointestinal irritation such as gastritis, acid reflux, or viral gastroenteritis.",
        "watch_for": ["Vomiting", "Diarrhea / Loose Stools", "Fever", "Loss of Appetite"],
    },
    {
        "pair": {"stomach_pain", "diarrhea"},
        "meaning": "Stomach pain combined with loose stools strongly suggests an acute digestive tract infection or food intolerance.",
        "watch_for": ["Vomiting", "Fever", "Dehydration / Dry Mouth", "Fatigue / Weakness"],
    },
    {
        "pair": {"fatigue", "dizziness"},
        "meaning": "Tiredness combined with dizziness frequently relates to dehydration, low blood sugar, anemia, or blood pressure fluctuations.",
        "watch_for": ["Heart Palpitations", "Headache", "Pale Skin", "Shortness of Breath"],
    },
    {
        "pair": {"fever", "body_ache"},
        "meaning": "Fever and widespread body aches are hallmark signs of systemic viral illnesses such as seasonal flu or dengue-like viral fevers.",
        "watch_for": ["Headache", "Fatigue / Weakness", "Skin Rash / Itching", "Loss of Appetite"],
    },
    {
        "pair": {"runny_nose", "facial_pressure"},
        "meaning": "Nasal congestion with facial pressure suggests sinus inflammation or allergic congestion.",
        "watch_for": ["Headache", "Sore Throat", "Cough"],
    },
    {
        "pair": {"chest_pain", "acidity"},
        "meaning": "Burning discomfort behind the breastbone with acidity may relate to acid reflux, though cardiac causes should always be ruled out if pressure or breathlessness is present.",
        "watch_for": ["Shortness of Breath", "Sweating", "Nausea"],
    },
    {
        "pair": {"burning_urination", "fever"},
        "meaning": "Burning urination with fever can indicate a urinary tract infection that may be spreading upward and needs prompt medical evaluation.",
        "watch_for": ["Lower Back / Flank Pain", "Stomach / Abdominal Pain", "Chills"],
    },
]

# Multi-disease condition profiles (no misleading numeric % scores; outputs Higher possibility / Moderate / Low)
CONDITIONS_CATALOG = [
    {
        "id": "viral_uri",
        "name": "Viral Upper Respiratory Infection (Common Cold)",
        "symptoms": {"cough": 2, "sore_throat": 3, "runny_nose": 3, "fever": 1, "headache": 1, "fatigue": 1},
        "associated": ["Runny or Stuffy Nose", "Sore Throat", "Mild Cough", "Sneezing", "Low-grade Fever"],
        "reasoning": "A combination of throat irritation, nasal congestion, or cough commonly matches a self-limiting upper respiratory viral infection.",
        "specialty": "General Physician",
        "base_severity": "Low",
    },
    {
        "id": "influenza",
        "name": "Influenza (Seasonal Flu)",
        "symptoms": {"fever": 3, "headache": 2, "body_ache": 3, "cough": 2, "fatigue": 2, "sore_throat": 1},
        "associated": ["Sudden Fever", "Body Aches", "Dry Cough", "Headache", "Chills & Exhaustion"],
        "reasoning": "Fever paired with headache, fatigue, body aches, or cough fits the systemic pattern commonly seen with seasonal influenza.",
        "specialty": "General Physician",
        "base_severity": "Moderate",
    },
    {
        "id": "migraine",
        "name": "Migraine",
        "symptoms": {"headache": 3, "nausea": 2, "sensitivity_to_light": 3, "dizziness": 1, "vomiting": 1},
        "associated": ["Throbbing One-Sided Headache", "Nausea", "Light/Sound Sensitivity", "Visual Aura"],
        "reasoning": "Headache accompanied by nausea, dizziness, or sensory sensitivity is characteristic of migraine episodes.",
        "specialty": "Neurologist",
        "base_severity": "Moderate",
    },
    {
        "id": "tension_headache",
        "name": "Tension-Type Headache",
        "symptoms": {"headache": 3, "fatigue": 1, "stiff_neck": 1},
        "associated": ["Band-like Head Pressure", "Neck or Shoulder Tightness", "Eye Strain", "Stress or Fatigue"],
        "reasoning": "A dull, aching headache without severe neurological warning signs frequently aligns with tension headaches related to stress, posture, or dehydration.",
        "specialty": "General Physician",
        "base_severity": "Low",
    },
    {
        "id": "gastroenteritis",
        "name": "Acute Gastroenteritis (Stomach Flu)",
        "symptoms": {"stomach_pain": 3, "nausea": 2, "vomiting": 3, "diarrhea": 3, "fever": 1, "fatigue": 1, "loss_of_appetite": 1},
        "associated": ["Abdominal Cramps", "Nausea or Vomiting", "Loose Stools", "Mild Fever", "Dehydration Risk"],
        "reasoning": "Abdominal pain along with nausea, vomiting, or diarrhea is typical of acute viral or foodborne gastroenteritis.",
        "specialty": "Gastroenterologist",
        "base_severity": "Moderate",
    },
    {
        "id": "gerd_gastritis",
        "name": "Acid Reflux (GERD) / Gastritis",
        "symptoms": {"stomach_pain": 3, "acidity": 3, "nausea": 1, "chest_pain": 1, "loss_of_appetite": 1},
        "associated": ["Upper Abdominal Burning", "Heartburn After Meals", "Bloating", "Sour Burping"],
        "reasoning": "Upper stomach discomfort, acidity, or post-meal burning suggests irritation of the stomach lining or acid reflux.",
        "specialty": "Gastroenterologist",
        "base_severity": "Low",
    },
    {
        "id": "dehydration_hypoglycemia",
        "name": "Dehydration or Low Blood Sugar",
        "symptoms": {"dizziness": 3, "fatigue": 3, "headache": 2, "sweating": 2, "nausea": 1, "palpitations": 1},
        "associated": ["Lightheadedness on Standing", "Weakness", "Dry Mouth", "Headache", "Shakiness"],
        "reasoning": "Dizziness combined with tiredness, headache, or sweating often reflects low fluid intake, electrolyte imbalance, or dipped blood glucose.",
        "specialty": "General Physician",
        "base_severity": "Moderate",
    },
    {
        "id": "anemia",
        "name": "Iron-Deficiency Anemia",
        "symptoms": {"fatigue": 3, "dizziness": 2, "shortness_of_breath": 2, "headache": 1, "palpitations": 2},
        "associated": ["Persistent Tiredness", "Dizziness", "Pale Skin", "Rapid Heartbeat on Exertion"],
        "reasoning": "Ongoing fatigue with dizziness or breathlessness on exertion can be linked to reduced red blood cell or hemoglobin levels.",
        "specialty": "General Physician",
        "base_severity": "Moderate",
    },
    {
        "id": "bppv_vertigo",
        "name": "Positional Vertigo (BPPV) / Inner Ear Balance Issue",
        "symptoms": {"dizziness": 3, "nausea": 2, "vomiting": 1},
        "associated": ["Spinning Sensation", "Triggered by Head Movement", "Brief Balance Loss", "Nausea"],
        "reasoning": "Spinning dizziness or unsteadiness, especially with nausea, may stem from inner-ear balance disturbances.",
        "specialty": "Neurologist",
        "base_severity": "Low",
    },
    {
        "id": "acute_sinusitis",
        "name": "Acute Sinusitis",
        "symptoms": {"facial_pressure": 3, "headache": 2, "runny_nose": 2, "cough": 1, "fever": 1, "sore_throat": 1},
        "associated": ["Pressure Around Eyes/Forehead", "Nasal Congestion", "Post-nasal Drip", "Headache"],
        "reasoning": "Congestion paired with facial pressure or forehead headache is consistent with sinus inflammation.",
        "specialty": "General Physician",
        "base_severity": "Low",
    },
    {
        "id": "allergic_rhinitis",
        "name": "Allergic Rhinitis / Seasonal Allergy",
        "symptoms": {"runny_nose": 3, "sore_throat": 1, "cough": 1, "skin_rash": 1, "headache": 1},
        "associated": ["Sneezing", "Itchy Eyes or Nose", "Clear Nasal Discharge", "Throat Tickle"],
        "reasoning": "Persistent sneezing, congestion, or mild throat tickle without high fever often points toward environmental allergies.",
        "specialty": "General Physician",
        "base_severity": "Low",
    },
    {
        "id": "dengue_viral",
        "name": "Dengue-like Viral Fever",
        "symptoms": {"fever": 3, "headache": 2, "body_ache": 3, "skin_rash": 2, "fatigue": 2, "nausea": 1, "loss_of_appetite": 1},
        "associated": ["High Fever", "Severe Joint/Muscle Pain", "Pain Behind Eyes", "Skin Rash", "Nausea"],
        "reasoning": "High fever paired with pronounced body aches, headache, or rash warrants evaluation for mosquito-borne viral fevers.",
        "specialty": "General Physician",
        "base_severity": "High",
    },
    {
        "id": "uti",
        "name": "Urinary Tract Infection (UTI)",
        "symptoms": {"burning_urination": 4, "stomach_pain": 1, "pelvic_pain": 2, "fever": 1, "fatigue": 1},
        "associated": ["Burning During Urination", "Frequent Urge to Urinate", "Lower Pelvic Discomfort", "Cloudy Urine"],
        "reasoning": "Painful or burning urination with lower abdominal discomfort is strongly characteristic of a urinary tract infection.",
        "specialty": "General Physician",
        "base_severity": "Moderate",
    },
    {
        "id": "contact_dermatitis",
        "name": "Contact Dermatitis / Skin Allergy",
        "symptoms": {"skin_rash": 4},
        "associated": ["Itchy Red Patches", "Dry or Swollen Skin", "Localized Blisters", "Triggered by Irritants"],
        "reasoning": "Itchy rash or redness on the skin commonly develops after contact with allergens, soaps, fabrics, or environmental triggers.",
        "specialty": "Dermatologist",
        "base_severity": "Low",
    },
    {
        "id": "asthma_bronchitis",
        "name": "Asthma Flare-up or Acute Bronchitis",
        "symptoms": {"shortness_of_breath": 3, "cough": 3, "chest_pain": 1, "fatigue": 1},
        "associated": ["Wheezing", "Chest Tightness", "Persistent Cough", "Shortness of Breath"],
        "reasoning": "Cough paired with breathlessness or chest tightness may indicate airway inflammation such as asthma or bronchitis.",
        "specialty": "General Physician",
        "base_severity": "High",
    },
    {
        "id": "cardiac_evaluation",
        "name": "Cardiovascular / Angina Evaluation Needed",
        "symptoms": {"chest_pain": 4, "shortness_of_breath": 2, "palpitations": 2, "sweating": 2, "dizziness": 1},
        "associated": ["Chest Pressure or Tightness", "Shortness of Breath", "Sweating", "Palpitations"],
        "reasoning": "Chest discomfort accompanied by palpitations, breathlessness, or sweating requires timely cardiac assessment.",
        "specialty": "Cardiologist",
        "base_severity": "High",
    },
    {
        "id": "gynecological_pain",
        "name": "Dysmenorrhea / Pelvic Discomfort",
        "symptoms": {"pelvic_pain": 4, "stomach_pain": 2, "fatigue": 1, "nausea": 1, "headache": 1},
        "associated": ["Lower Abdominal Cramping", "Back Ache", "Fatigue", "Nausea"],
        "reasoning": "Lower abdominal or pelvic cramping may relate to menstrual cramps, ovarian cysts, or other gynecological causes.",
        "specialty": "Gynecologist",
        "base_severity": "Low",
    },
    {
        "id": "anxiety_stress",
        "name": "Stress / Anxiety-Related Physical Symptoms",
        "symptoms": {"palpitations": 3, "dizziness": 2, "shortness_of_breath": 1, "sweating": 2, "headache": 1, "stomach_pain": 1},
        "associated": ["Racing Heart", "Restlessness", "Sweating", "Lightheadedness", "Muscle Tension"],
        "reasoning": "Episodes of rapid heartbeat, sweating, and lightheadedness can occur during heightened stress or anxiety, though medical causes should also be considered.",
        "specialty": "General Physician",
        "base_severity": "Moderate",
    },
]

# Dynamic follow-up question templates
FOLLOW_UP_BANK = {
    "duration": {
        "id": "q_duration",
        "field": "duration",
        "question": {
            "en": "When did your symptoms start?",
            "kn": "ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳು ಯಾವಾಗ ಪ್ರಾರಂಭವಾದವು?",
            "hi": "आपके लक्षण कब शुरू हुए?",
            "hinglish": "Aapke symptoms kab shuru hue?",
        },
        "options": {
            "en": ["Started today", "1–3 days ago", "4–7 days ago", "More than a week"],
            "kn": ["ಇಂದು ಪ್ರಾರಂಭವಾಯಿತು", "1–3 ದಿನಗಳ ಹಿಂದೆ", "4–7 ದಿನಗಳ ಹಿಂದೆ", "ಒಂದು ವಾರಕ್ಕಿಂತ ಹೆಚ್ಚು"],
            "hi": ["आज शुरू हुए", "1–3 दिन पहले", "4–7 दिन पहले", "एक हफ्ते से ज्यादा"],
            "hinglish": ["Aaj shuru hue", "1–3 din pehle", "4–7 din pehle", "1 hafte se zyada"],
        },
    },
    "severity": {
        "id": "q_severity",
        "field": "severity",
        "question": {
            "en": "How severe are your symptoms right now?",
            "kn": "ಈಗ ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳು ಎಷ್ಟು ತೀವ್ರವಾಗಿವೆ?",
            "hi": "अभी आपके लक्षण कितने गंभीर हैं?",
            "hinglish": "Abhi aapke symptoms kitne severe hain?",
        },
        "options": {
            "en": ["Mild (manageable)", "Moderate (affecting daily routine)", "Severe (hard to tolerate)"],
            "kn": ["ಸೌಮ್ಯ (ನಿರ್ವಹಿಸಬಹುದು)", "ಮಧ್ಯಮ (ದಿನಚರಿಗೆ ತೊಂದರೆ)", "ತೀವ್ರ (ಸಹಿಸಲು ಕಷ್ಟ)"],
            "hi": ["हल्के (संभाले जा सकते हैं)", "मध्यम (दैनिक काम में दिक्कत)", "गंभीर (सहन करना मुश्किल)"],
            "hinglish": ["Mild (manageable)", "Moderate (routine affect ho raha hai)", "Severe (bahut zyada)"],
        },
    },
    "pattern": {
        "id": "q_pattern",
        "field": "pattern",
        "question": {
            "en": "Is the discomfort continuous or does it come and go?",
            "kn": "ಈ ತೊಂದರೆ ನಿರಂತರವಾಗಿದೆಯೇ ಅಥವಾ ಆಗಾಗ್ಗೆ ಬರುತ್ತದೆಯೇ?",
            "hi": "क्या यह तकलीफ लगातार है या रुक-रुक कर होती है?",
            "hinglish": "Kya yeh pain lagatar hai ya ruk-ruk kar hota hai?",
        },
        "options": {
            "en": ["Continuous", "Comes and goes", "Worse at night / morning"],
            "kn": ["ನಿರಂತರವಾಗಿದೆ", "ಆಗಾಗ್ಗೆ ಬರುತ್ತದೆ", "ರಾತ್ರಿ / ಬೆಳಿಗ್ಗೆ ಹೆಚ್ಚು"],
            "hi": ["लगातार", "रुक-रुक कर", "रात / सुबह ज्यादा"],
            "hinglish": ["Continuous hai", "Aata-jaata rehta hai", "Raat / subah zyada"],
        },
    },
    "headache_extra": {
        "id": "q_headache_extra",
        "field": "associated_neuro",
        "question": {
            "en": "Are you also experiencing fever, nausea, or sensitivity to bright light?",
            "kn": "ನಿಮಗೆ ಜ್ವರ, ವಾಕರಿಕೆ ಅಥವಾ ಬೆಳಕಿಗೆ ಸೂಕ್ಷ್ಮತೆ ಇದೆಯೇ?",
            "hi": "क्या आपको बुखार, मतली या तेज रोशनी से परेशानी भी हो रही है?",
            "hinglish": "Kya aapko bukhar, nausea ya tez roshni se dikkat bhi hai?",
        },
        "options": {
            "en": ["Yes, I have nausea", "Yes, sensitivity to light", "Yes, I have a fever", "None of these"],
            "kn": ["ಹೌದು, ವಾಕರಿಕೆ ಇದೆ", "ಹೌದು, ಬೆಳಕಿಗೆ ಸೂಕ್ಷ್ಮತೆ", "ಹೌದು, ಜ್ವರ ಇದೆ", "ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಇಲ್ಲ"],
            "hi": ["हाँ, मतली है", "हाँ, रोशनी से परेशानी", "हाँ, बुखार है", "इनमें से कुछ नहीं"],
            "hinglish": ["Haan, nausea hai", "Haan, light sensitivity hai", "Haan, bukhar hai", "Inme se kuch nahi"],
        },
    },
    "respiratory_extra": {
        "id": "q_respiratory_extra",
        "field": "associated_resp",
        "question": {
            "en": "Are you experiencing shortness of breath, high fever, or body aches?",
            "kn": "ನಿಮಗೆ ಉಸಿರಾಟದ ತೊಂದರೆ, ಹೆಚ್ಚಿನ ಜ್ವರ ಅಥವಾ ಮೈಕೈ ನೋವು ಇದೆಯೇ?",
            "hi": "क्या आपको सांस फूलना, तेज बुखार या बदन दर्द भी है?",
            "hinglish": "Kya aapko saans phoolna, tez bukhar ya body ache bhi hai?",
        },
        "options": {
            "en": ["Yes, body aches", "Yes, fever", "Yes, shortness of breath", "None of these"],
            "kn": ["ಹೌದು, ಮೈಕೈ ನೋವು", "ಹೌದು, ಜ್ವರ", "ಹೌದು, ಉಸಿರಾಟದ ತೊಂದರೆ", "ಯಾವುದೂ ಇಲ್ಲ"],
            "hi": ["हाँ, बदन दर्द", "हाँ, बुखार", "हाँ, सांस फूलना", "इनमें से कुछ नहीं"],
            "hinglish": ["Haan, body ache", "Haan, bukhar", "Haan, saans phoolna", "Kuch nahi"],
        },
    },
    "gi_extra": {
        "id": "q_gi_extra",
        "field": "associated_gi",
        "question": {
            "en": "Do you have nausea, vomiting, loose stools, or acidity/heartburn?",
            "kn": "ನಿಮಗೆ ವಾಕರಿಕೆ, ವಾಂತಿ, ಭೇದಿ ಅಥವಾ ಆಮ್ಲೀಯತೆ (ಎದೆ ಉರಿ) ಇದೆಯೇ?",
            "hi": "क्या आपको मतली, उल्टी, दस्त या एसिडिटी/जलन हो रही है?",
            "hinglish": "Kya aapko nausea, ulti, dast ya acidity/jalan ho rahi hai?",
        },
        "options": {
            "en": ["Nausea / Vomiting", "Loose stools / Diarrhea", "Acidity / Heartburn", "None of these"],
            "kn": ["ವಾಕರಿಕೆ / ವಾಂತಿ", "ಭೇದಿ", "ಆಮ್ಲೀಯತೆ / ಎದೆ ಉರಿ", "ಯಾವುದೂ ಇಲ್ಲ"],
            "hi": ["मतली / उल्टी", "दस्त", "एसिडिटी / जलन", "इनमें से कुछ नहीं"],
            "hinglish": ["Nausea / Ulti", "Loose stools / Dast", "Acidity / Heartburn", "Kuch nahi"],
        },
    },
    "fatigue_extra": {
        "id": "q_fatigue_extra",
        "field": "associated_fatigue",
        "question": {
            "en": "Have you noticed dehydration, skipped meals, palpitations, or recent fever?",
            "kn": "ನೀವು ಕಡಿಮೆ ನೀರು ಕುಡಿದಿದ್ದೀರಾ, ಊಟ ಬಿಟ್ಟಿದ್ದೀರಾ ಅಥವಾ ಎದೆ ಬಡಿತ ಹೆಚ್ಚಾಗಿದೆಯೇ?",
            "hi": "क्या पानी कम पिया है, खाना छूटा है, या दिल की धड़कन तेज लग रही है?",
            "hinglish": "Kya dehydration, skipped meals, palpitations ya recent fever hua hai?",
        },
        "options": {
            "en": ["Low water / skipped meals", "Fast heartbeat / palpitations", "Recent fever", "None of these"],
            "kn": ["ಕಡಿಮೆ ನೀರು / ಊಟ ಬಿಟ್ಟಿದ್ದೇನೆ", "ವೇಗದ ಎದೆ ಬಡಿತ", "ಇತ್ತೀಚಿನ ಜ್ವರ", "ಯಾವುದೂ ಇಲ್ಲ"],
            "hi": ["कम पानी / खाना छूटा", "तेज धड़कन", "हाल में बुखार", "कुछ नहीं"],
            "hinglish": ["Kam paani / skipped meal", "Fast heartbeat", "Recent fever", "Kuch nahi"],
        },
    },
}

# Medicine Information Database (Informational only — no prescribing or dosage advice)
MEDICINE_DATABASE = [
    {
        "id": "paracetamol",
        "name": "Paracetamol (Acetaminophen / Dolo / Crocin)",
        "generic_name": "Acetaminophen",
        "category": "Analgesic & Antipyretic (Pain & Fever Reliever)",
        "general_uses": [
            "Helps reduce mild-to-moderate fever.",
            "Provides relief from headaches, muscle aches, toothaches, and mild body pain.",
        ],
        "common_side_effects": [
            "Generally well tolerated when used appropriately.",
            "Occasional mild nausea or stomach upset.",
            "Rare skin rash or allergic reaction.",
        ],
        "precautions": [
            "Avoid exceeding the labeled daily limit—excessive intake can cause serious liver injury.",
            "Check combination cold/flu medicines so you do not accidentally double-dose acetaminophen.",
            "Use caution and consult a clinician if you have liver disease or consume alcohol regularly.",
        ],
        "important_interactions": [
            "Heavy alcohol consumption increases liver stress.",
            "Blood thinners such as warfarin (with frequent/regular use).",
            "Certain anti-seizure medications (e.g., carbamazepine, phenytoin) and isoniazid.",
        ],
        "when_to_consult_doctor": [
            "If fever persists beyond 3 days or remains very high.",
            "If yellowing of eyes/skin, dark urine, or severe upper-right abdominal pain develops.",
            "Before giving to infants, during pregnancy, or with existing liver conditions.",
        ],
    },
    {
        "id": "ibuprofen",
        "name": "Ibuprofen (Advil / Brufen / Motrin)",
        "generic_name": "Ibuprofen",
        "category": "NSAID (Anti-inflammatory & Pain Reliever)",
        "general_uses": [
            "Reduces inflammation, swelling, joint/muscle aches, headaches, and menstrual cramps.",
            "Helps lower fever.",
        ],
        "common_side_effects": [
            "Stomach irritation, heartburn, or indigestion.",
            "Mild nausea or dizziness.",
            "Fluid retention or slight increase in blood pressure.",
        ],
        "precautions": [
            "Often taken with food or milk to minimize stomach irritation.",
            "Use extra caution if you have stomach ulcers, kidney disease, asthma, or high blood pressure.",
            "Avoid in late pregnancy unless specifically advised by a doctor.",
        ],
        "important_interactions": [
            "Blood thinners (warfarin, apixaban) and low-dose aspirin—higher bleeding risk.",
            "Other NSAIDs (naproxen, diclofenac)—avoid combining.",
            "Blood pressure medicines (ACE inhibitors, ARBs, diuretics) and lithium.",
        ],
        "when_to_consult_doctor": [
            "If you notice black/tarry stools, stomach pain, or vomiting blood.",
            "If swelling in legs/ankles, reduced urination, or breathing difficulty occurs.",
            "Before regular or long-term use.",
        ],
    },
    {
        "id": "cetirizine",
        "name": "Cetirizine (Zyrtec / Cetzine / Okacet)",
        "generic_name": "Cetirizine Hydrochloride",
        "category": "Second-Generation Antihistamine",
        "general_uses": [
            "Relieves allergy symptoms such as sneezing, runny nose, watery eyes, and itchy throat.",
            "Helps manage itching and hives (urticaria).",
        ],
        "common_side_effects": [
            "Mild drowsiness or fatigue in some people.",
            "Dry mouth.",
            "Mild headache or stomach discomfort.",
        ],
        "precautions": [
            "Be cautious when driving or operating machinery until you know if it makes you drowsy.",
            "Discuss with a doctor if you have kidney impairment.",
        ],
        "important_interactions": [
            "Alcohol and sedative medications may increase drowsiness.",
            "Central nervous system depressants (sleep aids, certain anxiety medicines).",
        ],
        "when_to_consult_doctor": [
            "If hives are accompanied by facial/lip swelling or trouble breathing (seek emergency care).",
            "If allergy symptoms do not improve or interfere with sleep/breathing.",
        ],
    },
    {
        "id": "omeprazole",
        "name": "Omeprazole (Prilosec / Omez)",
        "generic_name": "Omeprazole",
        "category": "Proton Pump Inhibitor (Acid Reducer)",
        "general_uses": [
            "Reduces stomach acid in acid reflux (GERD) and frequent heartburn.",
            "Used under medical supervision for stomach ulcers and gastritis.",
        ],
        "common_side_effects": [
            "Mild headache or abdominal gas.",
            "Nausea, constipation, or loose stools.",
        ],
        "precautions": [
            "Long-term unsupervised use may affect magnesium, vitamin B12, or calcium absorption.",
            "Does not provide instant relief like antacids; typically works over several days.",
        ],
        "important_interactions": [
            "Clopidogrel (a blood thinner)—may reduce its effectiveness.",
            "Methotrexate, certain antifungals (ketoconazole), and iron supplements.",
        ],
        "when_to_consult_doctor": [
            "If you have difficulty swallowing, unexplained weight loss, or persistent vomiting.",
            "If heartburn lasts more than 2 weeks or mimics chest pressure.",
        ],
    },
    {
        "id": "pantoprazole",
        "name": "Pantoprazole (Pan 40 / Pantocid / Protonix)",
        "generic_name": "Pantoprazole Sodium",
        "category": "Proton Pump Inhibitor (Acid Reducer)",
        "general_uses": [
            "Helps manage acid reflux (GERD), erosive esophagitis, and acid-related stomach irritation.",
        ],
        "common_side_effects": [
            "Headache, mild diarrhea, or stomach discomfort.",
            "Occasional dizziness or joint ache.",
        ],
        "precautions": [
            "Should be reviewed periodically with a physician if taken long term.",
            "Inform your doctor if you have severe liver issues or osteoporosis risk.",
        ],
        "important_interactions": [
            "Warfarin, methotrexate, and medications requiring stomach acid for absorption.",
        ],
        "when_to_consult_doctor": [
            "If severe watery diarrhea develops or symptoms persist despite treatment.",
            "If acid symptoms are accompanied by chest pain or black stools.",
        ],
    },
    {
        "id": "amoxicillin",
        "name": "Amoxicillin (Amoxil / Mox)",
        "generic_name": "Amoxicillin",
        "category": "Penicillin-Class Antibiotic (Prescription Only)",
        "general_uses": [
            "Prescribed by doctors for specific bacterial infections (such as certain ear, throat, dental, or chest infections).",
            "Does NOT treat viral illnesses like the common cold or seasonal flu.",
        ],
        "common_side_effects": [
            "Mild diarrhea or loose stools.",
            "Nausea or mild stomach upset.",
            "Skin rash (always report to your doctor).",
        ],
        "precautions": [
            "Never take antibiotics without a doctor's prescription.",
            "Do NOT use if you have a known penicillin or beta-lactam allergy.",
            "When prescribed, complete the full prescribed course unless your doctor advises stopping.",
        ],
        "important_interactions": [
            "Blood thinners (warfarin), methotrexate, and allopurinol (higher rash risk).",
        ],
        "when_to_consult_doctor": [
            "Immediately if hives, swelling, wheezing, or widespread rash occurs.",
            "If severe persistent diarrhea develops during or after antibiotic use.",
        ],
    },
    {
        "id": "azithromycin",
        "name": "Azithromycin (Azee / Zithromax)",
        "generic_name": "Azithromycin",
        "category": "Macrolide Antibiotic (Prescription Only)",
        "general_uses": [
            "Prescribed by physicians for certain bacterial respiratory, ear, or skin infections.",
            "Ineffective against viral infections.",
        ],
        "common_side_effects": [
            "Nausea, abdominal cramping, or loose stools.",
            "Mild headache.",
        ],
        "precautions": [
            "Prescription-only medication; improper use contributes to antibiotic resistance.",
            "Inform your clinician if you have heart rhythm conditions (QT prolongation) or liver disease.",
        ],
        "important_interactions": [
            "Heart rhythm medications (amiodarone, sotalol), warfarin, and certain antacids containing aluminum/magnesium.",
        ],
        "when_to_consult_doctor": [
            "If irregular heartbeat, fainting, jaundice, or allergic reaction appears.",
            "Before taking for any fever or cough—a doctor should confirm if an antibiotic is needed.",
        ],
    },
    {
        "id": "metformin",
        "name": "Metformin (Glucophage / Glycomet)",
        "generic_name": "Metformin Hydrochloride",
        "category": "Oral Antidiabetic (Biguanide – Prescription Only)",
        "general_uses": [
            "First-line prescription medication used to help control blood sugar levels in Type 2 Diabetes.",
            "Sometimes prescribed for insulin resistance / PCOS under physician supervision.",
        ],
        "common_side_effects": [
            "Stomach upset, bloating, nausea, or loose stools (often improves over time or with extended-release forms).",
            "Metallic taste.",
        ],
        "precautions": [
            "Requires periodic kidney function and Vitamin B12 monitoring by your doctor.",
            "Avoid excessive alcohol intake; inform doctors before imaging scans using contrast dye.",
        ],
        "important_interactions": [
            "Excessive alcohol, iodinated contrast dye, and certain medications affecting kidney function.",
        ],
        "when_to_consult_doctor": [
            "Urgently if unusual severe muscle pain, rapid breathing, extreme weakness, or severe stomach pain occurs.",
            "Never adjust your diabetes regimen without consulting your treating clinician.",
        ],
    },
    {
        "id": "ors",
        "name": "Oral Rehydration Salts (ORS / Electral)",
        "generic_name": "Glucose-Electrolyte Rehydration Solution",
        "category": "Fluid & Electrolyte Replacement",
        "general_uses": [
            "Helps prevent and manage mild-to-moderate dehydration caused by diarrhea, vomiting, or heat.",
            "Restores essential sodium, potassium, and fluids safely.",
        ],
        "common_side_effects": [
            "Generally very safe when mixed correctly with clean drinking water.",
            "Mild nausea if sipped too quickly.",
        ],
        "precautions": [
            "Always follow the packet mixing ratio with clean/boiled cooled water—too concentrated a mix can worsen dehydration.",
            "Consult a physician if you have severe kidney disease or strict sodium/potassium restrictions.",
        ],
        "important_interactions": [
            "Minimal drug interactions; check with a clinician if on potassium-sparing medications.",
        ],
        "when_to_consult_doctor": [
            "If unable to keep fluids down due to persistent vomiting.",
            "If signs of severe dehydration appear (very little urination, extreme dizziness, confusion, sunken eyes).",
        ],
    },
    {
        "id": "salbutamol",
        "name": "Salbutamol / Albuterol Inhaler (Asthalin / Ventolin)",
        "generic_name": "Salbutamol (Albuterol)",
        "category": "Short-Acting Bronchodilator (Prescription Rescue Inhaler)",
        "general_uses": [
            "Quick-relief inhaler prescribed to open tightened airways during asthma symptoms or wheezing.",
        ],
        "common_side_effects": [
            "Temporary shakiness (tremor) in hands.",
            "Slightly faster heartbeat or mild nervousness.",
            "Throat irritation.",
        ],
        "precautions": [
            "Needing your rescue inhaler frequently can mean asthma is poorly controlled and requires medical review.",
            "Inform your doctor about heart rhythm issues, high blood pressure, or thyroid conditions.",
        ],
        "important_interactions": [
            "Non-selective beta-blockers (e.g., propranolol) can reduce its effect.",
            "Certain diuretics and stimulant decongestants.",
        ],
        "when_to_consult_doctor": [
            "Seek emergency care immediately if breathing does not improve after using your prescribed rescue inhaler.",
            "Consult your doctor if you need rescue puffs more than twice a week.",
        ],
    },
    {
        "id": "aspirin",
        "name": "Aspirin (Ecosprin / Disprin)",
        "generic_name": "Acetylsalicylic Acid",
        "category": "NSAID & Antiplatelet Agent",
        "general_uses": [
            "Used at low doses under medical supervision for cardiovascular risk prevention.",
            "Also used for pain or fever in adults when appropriate.",
        ],
        "common_side_effects": [
            "Stomach irritation, heartburn, or easy bruising.",
            "Increased tendency to bleed.",
        ],
        "precautions": [
            "Do NOT give aspirin to children or teenagers with viral fevers due to the risk of Reye's syndrome.",
            "Do not start or stop daily preventive aspirin without consulting your physician.",
        ],
        "important_interactions": [
            "Blood thinners (warfarin, clopidogrel), other NSAIDs (ibuprofen), steroids, and alcohol.",
        ],
        "when_to_consult_doctor": [
            "If ringing in the ears, black stools, unusual bruising, or allergic wheezing occurs.",
        ],
    },
    {
        "id": "montelukast",
        "name": "Montelukast (Montair / Singulair)",
        "generic_name": "Montelukast Sodium",
        "category": "Leukotriene Receptor Antagonist (Prescription)",
        "general_uses": [
            "Prescribed for long-term asthma maintenance and allergic rhinitis symptom control.",
            "Not a rescue medicine for sudden asthma attacks.",
        ],
        "common_side_effects": [
            "Headache, mild stomach pain, or fatigue.",
            "Vivid dreams or mood changes in some individuals.",
        ],
        "precautions": [
            "Monitor for any new mood changes, agitation, or sleep disturbances and report them promptly.",
        ],
        "important_interactions": [
            "Phenobarbital, rifampin, and gemfibrozil.",
        ],
        "when_to_consult_doctor": [
            "If behavioral, sleep, or mood changes appear.",
            "If acute wheezing or breathlessness occurs.",
        ],
    },
    {
        "id": "atorvastatin",
        "name": "Atorvastatin (Lipitor / Atorva)",
        "generic_name": "Atorvastatin Calcium",
        "category": "Statin (Cholesterol-Lowering Medication – Prescription)",
        "general_uses": [
            "Prescribed to lower elevated LDL cholesterol and triglycerides and reduce long-term heart risk.",
        ],
        "common_side_effects": [
            "Mild muscle aches or joint discomfort.",
            "Mild digestive upset or headache.",
        ],
        "precautions": [
            "Periodic liver enzyme and lipid panel blood tests are typically recommended by doctors.",
            "Avoid large quantities of grapefruit juice.",
        ],
        "important_interactions": [
            "Certain antibiotics (clarithromycin), antifungals, cyclosporine, and heavy alcohol use.",
        ],
        "when_to_consult_doctor": [
            "If unexplained severe muscle pain, tenderness, weakness, or dark brown urine develops.",
        ],
    },
    {
        "id": "vitamin_d3",
        "name": "Vitamin D3 (Cholecalciferol)",
        "generic_name": "Cholecalciferol",
        "category": "Vitamin Supplement",
        "general_uses": [
            "Supports calcium absorption, bone strength, muscle function, and immune health.",
            "Often recommended when blood tests show Vitamin D deficiency.",
        ],
        "common_side_effects": [
            "Usually well tolerated at recommended nutritional amounts.",
            "Excessive intake over time can cause nausea, constipation, or high blood calcium.",
        ],
        "precautions": [
            "Avoid taking high-dose supplements indefinitely without periodic blood-level checks.",
            "Consult a doctor if you have kidney stones, hypercalcemia, or parathyroid disorders.",
        ],
        "important_interactions": [
            "Thiazide diuretics, steroids, and certain weight-loss/cholesterol binders (orlistat, cholestyramine).",
        ],
        "when_to_consult_doctor": [
            "Before starting high-strength weekly/monthly regimens, or if excessive thirst and nausea develop.",
        ],
    },
]

# Disease Information Hub Database
DISEASE_DATABASE = [
    {
        "id": "migraine",
        "name": "Migraine",
        "category": "Neurological",
        "overview": "Migraine is a neurological condition that causes recurring moderate-to-severe headaches, often throbbing on one side of the head, frequently accompanied by nausea or sensitivity to light and sound.",
        "causes": [
            "Complex interactions between brain nerve pathways, blood vessels, and chemical messengers like CGRP and serotonin.",
            "Common triggers include stress, skipped meals, dehydration, irregular sleep, hormonal shifts, and bright lights.",
        ],
        "symptoms": [
            "Throbbing or pulsing headache (often unilateral)",
            "Nausea or vomiting",
            "Sensitivity to light, noise, or smells",
            "Visual aura (flashing lights or zigzag lines) in some people",
        ],
        "risk_factors": [
            "Family history of migraines",
            "Hormonal fluctuations",
            "Chronic stress or irregular sleep schedules",
        ],
        "prevention": [
            "Keep a consistent sleep and meal schedule.",
            "Stay well hydrated and identify personal triggers using a headache diary.",
            "Practice stress-reduction techniques; discuss preventive options with a doctor if frequent.",
        ],
        "treatment_approaches": [
            "Resting in a quiet, dark room with cool compresses.",
            "Doctor-guided acute relief medications and, for frequent episodes, preventive therapies.",
        ],
        "when_to_seek_attention": [
            "Sudden 'thunderclap' worst headache of life.",
            "Headache with fever, stiff neck, confusion, vision loss, or weakness/numbness on one side.",
            "New headaches starting after age 50 or worsening steadily over weeks.",
        ],
    },
    {
        "id": "influenza",
        "name": "Influenza (Seasonal Flu)",
        "category": "Infectious / Respiratory",
        "overview": "Influenza is a contagious viral infection affecting the nose, throat, and lungs. Unlike a mild cold, flu tends to come on abruptly with fever, body aches, and marked fatigue.",
        "causes": [
            "Influenza A or B viruses spread through respiratory droplets when infected individuals cough, sneeze, or talk.",
        ],
        "symptoms": [
            "Sudden fever and chills",
            "Body aches and muscle soreness",
            "Dry cough and sore throat",
            "Headache and significant tiredness",
        ],
        "risk_factors": [
            "Older adults, young children, and pregnant individuals",
            "Chronic lung, heart, kidney, or immune conditions",
            "Close indoor contact during flu season",
        ],
        "prevention": [
            "Annual seasonal influenza vaccination.",
            "Frequent handwashing and avoiding touching face in crowded settings.",
            "Covering coughs/sneezes and resting at home when ill.",
        ],
        "treatment_approaches": [
            "Rest, generous fluids, and supportive symptom relief.",
            "Clinician-prescribed antiviral medications when started early in higher-risk individuals.",
        ],
        "when_to_seek_attention": [
            "Shortness of breath, chest pain, or bluish lips.",
            "Persistent high fever, confusion, severe weakness, or symptoms that improve then sharply worsen.",
        ],
    },
    {
        "id": "type2_diabetes",
        "name": "Type 2 Diabetes",
        "category": "Endocrine / Metabolic",
        "overview": "Type 2 diabetes is a chronic metabolic condition in which the body becomes resistant to insulin or does not produce enough insulin to keep blood glucose within healthy ranges.",
        "causes": [
            "Insulin resistance in muscle, fat, and liver cells combined with gradual decline in pancreatic insulin output.",
            "Influenced by genetics, body weight, physical inactivity, and dietary patterns.",
        ],
        "symptoms": [
            "Increased thirst and frequent urination",
            "Unexplained fatigue",
            "Blurred vision",
            "Slow-healing cuts or frequent minor infections (often mild or absent early on)",
        ],
        "risk_factors": [
            "Family history of diabetes",
            "Sedentary lifestyle and central weight gain",
            "History of gestational diabetes or PCOS",
            "High blood pressure or abnormal cholesterol",
        ],
        "prevention": [
            "Balanced high-fiber meals with controlled refined carbohydrates.",
            "At least 150 minutes per week of regular moderate physical activity.",
            "Routine HbA1c / fasting glucose screening if at elevated risk.",
        ],
        "treatment_approaches": [
            "Structured nutrition, weight management, and regular exercise.",
            "Blood sugar monitoring and physician-guided oral or injectable therapies.",
        ],
        "when_to_seek_attention": [
            "Very high blood sugar with nausea, vomiting, fruity breath, or rapid breathing.",
            "Low blood sugar warning signs (shakiness, cold sweats, confusion).",
            "Foot numbness, non-healing sores, or sudden vision changes.",
        ],
    },
    {
        "id": "hypertension",
        "name": "Hypertension (High Blood Pressure)",
        "category": "Cardiovascular",
        "overview": "Hypertension occurs when the force of blood pushing against artery walls remains consistently elevated, placing extra strain on the heart, brain, kidneys, and blood vessels over time.",
        "causes": [
            "Primary hypertension develops gradually from genetics, age, high sodium intake, stress, and lifestyle factors.",
            "Secondary hypertension can stem from kidney disease, thyroid disorders, or sleep apnea.",
        ],
        "symptoms": [
            "Often has NO noticeable symptoms ('silent condition').",
            "Very elevated pressure can occasionally cause morning headaches, dizziness, chest discomfort, or vision changes.",
        ],
        "risk_factors": [
            "High-salt diet and low physical activity",
            "Family history, smoking, excess alcohol, and chronic stress",
            "Diabetes or kidney disease",
        ],
        "prevention": [
            "Limit sodium intake and eat potassium-rich whole foods (fruits, vegetables).",
            "Regular aerobic exercise, healthy sleep, and routine blood pressure checks.",
        ],
        "treatment_approaches": [
            "Heart-healthy lifestyle adjustments (DASH-style diet, exercise, stress management).",
            "Doctor-prescribed blood pressure medications monitored regularly.",
        ],
        "when_to_seek_attention": [
            "Blood pressure readings >= 180/120 mmHg, especially with chest pain, shortness of breath, severe headache, or speech/vision changes (emergency).",
        ],
    },
    {
        "id": "gerd",
        "name": "Gastroesophageal Reflux Disease (GERD / Acid Reflux)",
        "category": "Gastrointestinal",
        "overview": "GERD occurs when stomach acid repeatedly flows back into the esophagus, irritating its lining and causing heartburn or regurgitation.",
        "causes": [
            "Weakening or inappropriate relaxation of the lower esophageal sphincter.",
            "Large/late meals, spicy or fatty foods, caffeine, obesity, or hiatal hernia.",
        ],
        "symptoms": [
            "Burning sensation in the chest (heartburn), especially after eating or lying down",
            "Sour or bitter fluid rising into the throat",
            "Upper stomach bloating or mild chronic throat clearing",
        ],
        "risk_factors": [
            "Lying flat soon after meals",
            "Smoking, alcohol, excess weight, or pregnancy",
        ],
        "prevention": [
            "Eat smaller meals and wait 2–3 hours before lying down.",
            "Elevate the head of the bed slightly and limit trigger foods.",
        ],
        "treatment_approaches": [
            "Dietary and meal-timing changes.",
            "Clinician-advised acid-suppressing medications (antacids, H2 blockers, or PPIs).",
        ],
        "when_to_seek_attention": [
            "Chest pain accompanied by shortness of breath, sweating, or jaw/arm pain (rule out heart emergency first).",
            "Difficulty swallowing, unintended weight loss, or vomiting blood.",
        ],
    },
    {
        "id": "gastroenteritis",
        "name": "Acute Gastroenteritis",
        "category": "Gastrointestinal",
        "overview": "Acute gastroenteritis is inflammation of the stomach and intestines, usually triggered by viral or bacterial infections from contaminated food, water, or close contact.",
        "causes": [
            "Viruses (such as norovirus or rotavirus), bacteria, or parasites.",
        ],
        "symptoms": [
            "Watery diarrhea and abdominal cramps",
            "Nausea and vomiting",
            "Low-grade fever, body aches, and fatigue",
        ],
        "risk_factors": [
            "Unclean drinking water or improperly stored food",
            "Close contact with infected individuals",
        ],
        "prevention": [
            "Wash hands thoroughly with soap before eating and after restroom use.",
            "Drink safe/filtered water and practice hygienic food handling.",
        ],
        "treatment_approaches": [
            "Small, frequent sips of Oral Rehydration Solution (ORS) and clear fluids.",
            "Bland, easy-to-digest foods as appetite returns; medical review if severe.",
        ],
        "when_to_seek_attention": [
            "Signs of dehydration (dizziness, very dry mouth, minimal urination).",
            "Blood in stool, high fever, severe abdominal pain, or inability to keep fluids down > 24 hours.",
        ],
    },
    {
        "id": "anemia",
        "name": "Iron-Deficiency Anemia",
        "category": "Hematological",
        "overview": "Iron-deficiency anemia develops when the body lacks sufficient iron to produce hemoglobin—the protein in red blood cells that carries oxygen throughout the body.",
        "causes": [
            "Inadequate dietary iron intake or poor absorption.",
            "Chronic blood loss (such as heavy menstrual periods or hidden GI bleeding).",
            "Increased iron demands during pregnancy or rapid growth.",
        ],
        "symptoms": [
            "Persistent fatigue and weakness",
            "Dizziness or lightheadedness",
            "Pale skin, cold hands/feet, brittle nails",
            "Shortness of breath or fast heartbeat during exertion",
        ],
        "risk_factors": [
            "Heavy menstrual bleeding or pregnancy",
            "Vegetarian/low-iron diets without fortification",
            "Celiac disease or chronic GI conditions",
        ],
        "prevention": [
            "Include iron-rich foods (spinach, lentils, beans, lean meats, fortified grains) paired with Vitamin C for better absorption.",
            "Routine CBC / ferritin testing if symptoms persist.",
        ],
        "treatment_approaches": [
            "Confirming the cause via blood work (CBC, serum ferritin).",
            "Doctor-guided iron supplementation and addressing any underlying source of blood loss.",
        ],
        "when_to_seek_attention": [
            "Chest pain, fainting, severe breathlessness, or very rapid heartbeat.",
            "Persistent fatigue affecting daily activities.",
        ],
    },
    {
        "id": "asthma",
        "name": "Asthma",
        "category": "Respiratory",
        "overview": "Asthma is a chronic airway condition in which the bronchial tubes become inflamed and narrowed, causing episodes of wheezing, coughing, and shortness of breath.",
        "causes": [
            "Airway hyper-responsiveness driven by genetics and environmental triggers like dust mites, pollen, smoke, cold air, or viral infections.",
        ],
        "symptoms": [
            "Wheezing (whistling sound when exhaling)",
            "Shortness of breath and chest tightness",
            "Coughing that worsens at night, early morning, or with exercise",
        ],
        "risk_factors": [
            "Allergies, eczema, or family history of asthma",
            "Air pollution, smoke exposure, or occupational irritants",
        ],
        "prevention": [
            "Identify and minimize exposure to known triggers.",
            "Follow a personalized Asthma Action Plan with your physician.",
        ],
        "treatment_approaches": [
            "Controller inhalers to reduce ongoing airway inflammation.",
            "Prescribed quick-relief rescue inhalers for sudden symptoms.",
        ],
        "when_to_seek_attention": [
            "Difficulty speaking in full sentences, bluish lips, or breathing not relieved by rescue inhaler (emergency).",
            "Frequent nighttime waking due to coughing or wheezing.",
        ],
    },
    {
        "id": "uti",
        "name": "Urinary Tract Infection (UTI)",
        "category": "Urological",
        "overview": "A UTI is an infection affecting any part of the urinary system—most commonly the bladder—usually caused by bacteria entering the urinary tract.",
        "causes": [
            "Bacteria (most often E. coli) ascending into the urethra and bladder.",
        ],
        "symptoms": [
            "Burning or pain during urination",
            "Frequent, urgent need to pass small amounts of urine",
            "Cloudy or strong-smelling urine",
            "Lower abdominal or pelvic pressure",
        ],
        "risk_factors": [
            "Low fluid intake or holding urine for long periods",
            "Female anatomy, diabetes, kidney stones, or catheter use",
        ],
        "prevention": [
            "Drink plenty of water throughout the day.",
            "Do not delay urination and maintain gentle personal hygiene.",
        ],
        "treatment_approaches": [
            "Urine evaluation by a clinician.",
            "Doctor-prescribed targeted antibiotic therapy and adequate hydration.",
        ],
        "when_to_seek_attention": [
            "Fever, chills, nausea/vomiting, or lower back/flank pain (possible kidney involvement—seek prompt care).",
            "Symptoms during pregnancy or blood in urine.",
        ],
    },
    {
        "id": "dengue",
        "name": "Dengue Fever",
        "category": "Infectious",
        "overview": "Dengue is a mosquito-borne viral illness transmitted by Aedes mosquitoes, common in tropical and subtropical regions.",
        "causes": [
            "Infection with one of four dengue virus serotypes transmitted via Aedes mosquito bites.",
        ],
        "symptoms": [
            "Sudden high fever",
            "Severe headache and pain behind the eyes",
            "Intense muscle and joint aches",
            "Nausea, fatigue, and sometimes a mild skin rash",
        ],
        "risk_factors": [
            "Living in or traveling to dengue-endemic regions, especially during monsoon seasons.",
            "Standing water near homes that breeds mosquitoes.",
        ],
        "prevention": [
            "Eliminate stagnant water containers around the home.",
            "Use mosquito repellents, window screens, and protective clothing.",
        ],
        "treatment_approaches": [
            "Prompt medical testing (NS1/IgM, CBC platelet monitoring).",
            "Careful hydration, rest, and doctor-guided fever management (avoid self-medicating with NSAIDs like ibuprofen/aspirin because of bleeding risk).",
        ],
        "when_to_seek_attention": [
            "Warning signs: severe abdominal pain, persistent vomiting, bleeding gums/nose, extreme restlessness, or sudden drop in platelets—seek immediate hospital care.",
        ],
    },
    {
        "id": "allergic_rhinitis",
        "name": "Allergic Rhinitis (Hay Fever)",
        "category": "Allergy / Respiratory",
        "overview": "Allergic rhinitis is an immune response to airborne allergens such as pollen, dust mites, mold, or pet dander, causing nasal and eye irritation.",
        "causes": [
            "Histamine release triggered by inhaling harmless environmental allergens.",
        ],
        "symptoms": [
            "Repeated sneezing and clear watery nasal discharge",
            "Itchy nose, eyes, or roof of the mouth",
            "Nasal congestion and mild fatigue",
        ],
        "risk_factors": [
            "Personal or family history of allergies, eczema, or asthma.",
        ],
        "prevention": [
            "Wash bedding in warm water, reduce indoor dust, and keep windows closed during high-pollen periods.",
        ],
        "treatment_approaches": [
            "Allergen avoidance and saline nasal rinses.",
            "Clinician-recommended antihistamines or nasal corticosteroid sprays.",
        ],
        "when_to_seek_attention": [
            "If wheezing, facial swelling, or chronic sinus infections develop.",
        ],
    },
    {
        "id": "eczema",
        "name": "Eczema (Atopic Dermatitis)",
        "category": "Dermatological",
        "overview": "Eczema is a non-contagious inflammatory skin condition causing dry, itchy, red, or scaly patches that can flare periodically.",
        "causes": [
            "A combination of a weakened skin moisture barrier, immune sensitivity, genetics, and environmental irritants.",
        ],
        "symptoms": [
            "Dry, sensitive, itchy skin",
            "Red or brownish-gray inflamed patches (often inside elbows, knees, hands, or neck)",
            "Occasional small fluid-filled bumps if scratched",
        ],
        "risk_factors": [
            "Personal or family history of eczema, asthma, or allergies",
            "Harsh soaps, dry winter air, fragrances, or wool fabrics",
        ],
        "prevention": [
            "Moisturize generously with fragrance-free creams right after lukewarm showers.",
            "Use mild soap-free cleansers and soft cotton clothing.",
        ],
        "treatment_approaches": [
            "Daily barrier moisturization and trigger avoidance.",
            "Dermatologist-guided anti-inflammatory topical creams when flares occur.",
        ],
        "when_to_seek_attention": [
            "Signs of skin infection (yellow crusting, pus, spreading warmth, or fever).",
            "Itching severe enough to disrupt sleep or daily life.",
        ],
    },
]

# Lab Reference Ranges for Medical Report Understanding
LAB_REFERENCE_RANGES = [
    {
        "key": "hemoglobin",
        "name": "Hemoglobin (Hb)",
        "patterns": [r"hemoglobin", r"\bhb\b", r"\bhgb\b"],
        "unit": "g/dL",
        "low": 12.0,
        "high": 17.5,
        "range_str": "12.0 – 17.5 g/dL (varies slightly by sex)",
        "low_exp": "Below typical range; lower hemoglobin can be associated with anemia, iron/B12 deficiency, or blood loss.",
        "high_exp": "Above typical range; can occur with dehydration, high altitude, smoking, or elevated red cell production.",
        "normal_exp": "Within the standard adult reference range, indicating healthy oxygen-carrying capacity.",
    },
    {
        "key": "wbc",
        "name": "White Blood Cell Count (WBC)",
        "patterns": [r"white blood cell", r"\bwbc\b", r"total leukocyte", r"\btlc\b"],
        "unit": "cells/µL",
        "low": 4000,
        "high": 11000,
        "range_str": "4,000 – 11,000 cells/µL",
        "low_exp": "Lower than usual; may occur during certain viral infections, medication effects, or nutritional deficiencies.",
        "high_exp": "Elevated above standard range; often reflects the immune system responding to infection or inflammation.",
        "normal_exp": "Within typical adult limits for immune cell counts.",
    },
    {
        "key": "platelets",
        "name": "Platelet Count",
        "patterns": [r"platelet", r"\bplt\b"],
        "unit": "lakhs/µL or /µL",
        "low": 150000,
        "high": 450000,
        "range_str": "150,000 – 450,000 /µL",
        "low_exp": "Below typical range (thrombocytopenia); can occur with viral fevers like dengue or certain medications and needs physician follow-up.",
        "high_exp": "Above typical range; sometimes seen temporarily with inflammation or iron deficiency.",
        "normal_exp": "Within normal range for healthy blood clotting.",
    },
    {
        "key": "fasting_glucose",
        "name": "Fasting Blood Glucose",
        "patterns": [r"fasting\s*blood\s*(?:glucose|sugar)", r"\bfbs\b", r"fasting\s*glucose", r"blood\s*glucose"],
        "unit": "mg/dL",
        "low": 70,
        "high": 99,
        "borderline_high": 125,
        "range_str": "70 – 99 mg/dL (100–125 borderline)",
        "low_exp": "Below 70 mg/dL suggests low blood sugar (hypoglycemia), which can cause dizziness or shakiness.",
        "borderline_exp": "In the 100–125 mg/dL range, often considered prediabetes / impaired fasting glucose; discuss lifestyle and follow-up testing with a doctor.",
        "high_exp": "At or above 126 mg/dL on fasting testing is elevated and warrants medical evaluation for diabetes.",
        "normal_exp": "Within the healthy fasting blood sugar range.",
    },
    {
        "key": "hba1c",
        "name": "HbA1c (Glycated Hemoglobin)",
        "patterns": [r"hba1c", r"glycated\s*hemoglobin", r"\ba1c\b"],
        "unit": "%",
        "low": 4.0,
        "high": 5.6,
        "borderline_high": 6.4,
        "range_str": "< 5.7% (5.7–6.4% borderline)",
        "low_exp": "Slightly low; review alongside your overall medical history.",
        "borderline_exp": "In the 5.7% – 6.4% prediabetes range, reflecting slightly elevated average blood sugar over the past 2–3 months.",
        "high_exp": "6.5% or higher indicates elevated average blood sugar over 2–3 months; follow up with your doctor.",
        "normal_exp": "Healthy 3-month average blood sugar range.",
    },
    {
        "key": "total_cholesterol",
        "name": "Total Cholesterol",
        "patterns": [r"total\s*cholesterol", r"serum\s*cholesterol", r"\bcholesterol\b(?!.*(?:ldl|hdl))"],
        "unit": "mg/dL",
        "low": 100,
        "high": 199,
        "borderline_high": 239,
        "range_str": "< 200 mg/dL",
        "low_exp": "Lower than average total cholesterol.",
        "borderline_exp": "Borderline elevated (200–239 mg/dL); heart-healthy diet and lipid breakdown review are helpful.",
        "high_exp": "Elevated (>= 240 mg/dL), which can increase long-term cardiovascular risk; review with your physician.",
        "normal_exp": "Within the desirable total cholesterol range.",
    },
    {
        "key": "ldl",
        "name": "LDL Cholesterol",
        "patterns": [r"\bldl\b", r"ldl cholesterol"],
        "unit": "mg/dL",
        "low": 0,
        "high": 100,
        "borderline_high": 159,
        "range_str": "< 100 mg/dL (optimal)",
        "low_exp": "Low LDL level.",
        "borderline_exp": "Above optimal (101–159 mg/dL); significance depends on your overall cardiovascular risk profile.",
        "high_exp": "Elevated LDL ('bad') cholesterol; discuss dietary adjustments or management with your doctor.",
        "normal_exp": "Optimal LDL cholesterol range.",
    },
    {
        "key": "hdl",
        "name": "HDL Cholesterol",
        "patterns": [r"\bhdl\b", r"hdl cholesterol"],
        "unit": "mg/dL",
        "low": 40,
        "high": 100,
        "range_str": ">= 40 mg/dL (higher is generally protective)",
        "low_exp": "Lower HDL ('good') cholesterol can slightly increase cardiovascular risk; regular exercise and healthy fats help raise it.",
        "high_exp": "Elevated HDL is usually considered protective.",
        "normal_exp": "Healthy protective HDL cholesterol level.",
    },
    {
        "key": "triglycerides",
        "name": "Triglycerides",
        "patterns": [r"triglycerides", r"\btg\b"],
        "unit": "mg/dL",
        "low": 0,
        "high": 149,
        "borderline_high": 199,
        "range_str": "< 150 mg/dL",
        "low_exp": "Low triglyceride level.",
        "borderline_exp": "Borderline high (150–199 mg/dL); reducing refined sugars and increasing activity often helps.",
        "high_exp": "Elevated triglycerides (>= 200 mg/dL); review with your physician.",
        "normal_exp": "Within the normal fasting triglyceride range.",
    },
    {
        "key": "tsh",
        "name": "TSH (Thyroid Stimulating Hormone)",
        "patterns": [r"\btsh\b", r"thyroid stimulating"],
        "unit": "mIU/L",
        "low": 0.4,
        "high": 4.5,
        "range_str": "0.4 – 4.5 mIU/L",
        "low_exp": "Low TSH can suggest an overactive thyroid (hyperthyroidism) and should be evaluated with Free T3/T4.",
        "high_exp": "Elevated TSH can suggest an underactive thyroid (hypothyroidism), which may contribute to fatigue or weight changes.",
        "normal_exp": "Within typical thyroid-stimulating hormone limits.",
    },
    {
        "key": "creatinine",
        "name": "Serum Creatinine",
        "patterns": [r"creatinine", r"serum creatinine"],
        "unit": "mg/dL",
        "low": 0.6,
        "high": 1.3,
        "range_str": "0.6 – 1.3 mg/dL",
        "low_exp": "Slightly low creatinine is often benign (for example, lower muscle mass).",
        "high_exp": "Elevated creatinine can reflect dehydration or reduced kidney filtration; follow up with your doctor.",
        "normal_exp": "Within normal adult kidney-filtration range.",
    },
    {
        "key": "alt",
        "name": "ALT / SGPT (Liver Enzyme)",
        "patterns": [r"\balt\b", r"\bsgpt\b"],
        "unit": "U/L",
        "low": 0,
        "high": 45,
        "range_str": "7 – 45 U/L",
        "low_exp": "Normal low range.",
        "high_exp": "Elevated liver enzyme; can be linked to fatty liver, viral irritation, medications, or alcohol.",
        "normal_exp": "Within standard reference limits for liver function.",
    },
    {
        "key": "ast",
        "name": "AST / SGOT (Liver Enzyme)",
        "patterns": [r"\bast\b", r"\bsgot\b"],
        "unit": "U/L",
        "low": 0,
        "high": 40,
        "range_str": "8 – 40 U/L",
        "low_exp": "Normal low range.",
        "high_exp": "Elevated AST can relate to liver irritation or intense muscle exertion; review alongside ALT.",
        "normal_exp": "Within typical adult reference limits.",
    },
    {
        "key": "vitamin_d",
        "name": "Vitamin D (25-OH)",
        "patterns": [r"vitamin\s*d\s*(?:\(\s*25\s*-?\s*oh\s*\))?", r"25\s*-?\s*oh\s*vitamin\s*d", r"25\s*hydroxy\s*vitamin\s*d"],
        "unit": "ng/mL",
        "low": 30,
        "high": 100,
        "range_str": "30 – 100 ng/mL",
        "low_exp": "Below 30 ng/mL indicates insufficient or deficient Vitamin D, which is very common and can contribute to fatigue or bone aches.",
        "high_exp": "Above 100 ng/mL may indicate excess supplementation; review your supplements with a doctor.",
        "normal_exp": "Sufficient Vitamin D status.",
    },
    {
        "key": "vitamin_b12",
        "name": "Vitamin B12",
        "patterns": [r"vitamin\s*b\s*-?12", r"\bb12\b"],
        "unit": "pg/mL",
        "low": 200,
        "high": 900,
        "range_str": "200 – 900 pg/mL",
        "low_exp": "Low Vitamin B12 can cause tiredness, dizziness, or tingling in hands/feet.",
        "high_exp": "Elevated B12 is frequently due to recent supplements; confirm with your clinician.",
        "normal_exp": "Within healthy Vitamin B12 limits.",
    },
    {
        "key": "crp",
        "name": "C-Reactive Protein (CRP)",
        "patterns": [r"\bcrp\b", r"c-reactive protein"],
        "unit": "mg/L",
        "low": 0,
        "high": 5.0,
        "range_str": "< 5.0 mg/L",
        "low_exp": "Low inflammation marker.",
        "high_exp": "Elevated CRP indicates active inflammation or infection somewhere in the body; your doctor interprets it alongside your symptoms.",
        "normal_exp": "No elevated systemic inflammation detected by CRP.",
    },
    {
        "key": "rbc",
        "name": "Red Blood Cell Count (RBC)",
        "patterns": [r"red\s*blood\s*cell(?:s)?(?:\s*count)?", r"\brbc(?:\s*count)?\b"],
        "unit": "million/µL",
        "low": 4.0,
        "high": 5.8,
        "range_str": "4.0 – 5.8 million/µL (varies slightly by sex)",
        "low_exp": "Lower RBC count can be associated with anemia, nutritional deficiency, or blood loss.",
        "high_exp": "Elevated RBC count can occur with dehydration, smoking, or high altitude.",
        "normal_exp": "Within the typical adult red blood cell count range.",
    },
    {
        "key": "random_glucose",
        "name": "Random / Post-Prandial Glucose",
        "patterns": [r"random\s*blood\s*(?:glucose|sugar)", r"post[\s-]*prandial\s*(?:glucose|sugar)", r"\brbs\b", r"\bppbs\b", r"random\s*glucose"],
        "unit": "mg/dL",
        "low": 70,
        "high": 140,
        "borderline_high": 199,
        "range_str": "70 – 140 mg/dL",
        "low_exp": "Below 70 mg/dL suggests low blood sugar (hypoglycemia).",
        "borderline_exp": "Between 141–199 mg/dL may warrant fasting glucose or HbA1c follow-up with a doctor.",
        "high_exp": "200 mg/dL or higher is elevated and requires clinical evaluation for diabetes.",
        "normal_exp": "Within the typical non-fasting blood glucose range.",
    },
    {
        "key": "bilirubin_total",
        "name": "Total Bilirubin (LFT)",
        "patterns": [r"total\s*bilirubin", r"bilirubin[\s,\-]*total", r"\bt\.?\s*bilirubin\b"],
        "unit": "mg/dL",
        "low": 0.1,
        "high": 1.2,
        "range_str": "0.1 – 1.2 mg/dL",
        "low_exp": "Low bilirubin is generally not clinically concerning.",
        "high_exp": "Elevated bilirubin can indicate liver irritation, bile duct obstruction, Gilbert syndrome, or red cell breakdown; review with a doctor.",
        "normal_exp": "Within normal adult total bilirubin limits.",
    },
    {
        "key": "alp",
        "name": "Alkaline Phosphatase (ALP – LFT)",
        "patterns": [r"alkaline\s*phosphatase", r"\balp\b"],
        "unit": "U/L",
        "low": 44,
        "high": 147,
        "range_str": "44 – 147 U/L",
        "low_exp": "Slightly low ALP can occasionally relate to nutritional deficiencies.",
        "high_exp": "Elevated ALP can be linked to liver/bile duct conditions or bone turnover; discuss with a physician.",
        "normal_exp": "Within normal adult ALP limits.",
    },
    {
        "key": "albumin",
        "name": "Serum Albumin (LFT)",
        "patterns": [r"serum\s*albumin", r"\balbumin\b"],
        "unit": "g/dL",
        "low": 3.5,
        "high": 5.0,
        "range_str": "3.5 – 5.0 g/dL",
        "low_exp": "Low albumin can occur with liver/kidney conditions, inflammation, or reduced protein intake.",
        "high_exp": "Mildly elevated albumin is most often related to dehydration.",
        "normal_exp": "Within healthy serum albumin limits.",
    },
    {
        "key": "bun",
        "name": "Blood Urea Nitrogen (BUN – KFT)",
        "patterns": [r"blood\s*urea\s*nitrogen", r"\bbun\b"],
        "unit": "mg/dL",
        "low": 7,
        "high": 20,
        "range_str": "7 – 20 mg/dL",
        "low_exp": "Low BUN can occur with low protein intake or overhydration.",
        "high_exp": "Elevated BUN can reflect dehydration, high protein intake, or reduced kidney clearance; review alongside creatinine.",
        "normal_exp": "Within standard adult BUN limits.",
    },
    {
        "key": "urea",
        "name": "Blood Urea (KFT)",
        "patterns": [r"blood\s*urea(?!\s*nitrogen)", r"serum\s*urea", r"\burea\b(?!\s*nitrogen)"],
        "unit": "mg/dL",
        "low": 15,
        "high": 45,
        "range_str": "15 – 45 mg/dL",
        "low_exp": "Slightly low urea is usually benign.",
        "high_exp": "Elevated blood urea can occur with dehydration or kidney strain; evaluate alongside creatinine.",
        "normal_exp": "Within standard adult blood urea limits.",
    },
    {
        "key": "uric_acid",
        "name": "Serum Uric Acid (KFT)",
        "patterns": [r"uric\s*acid", r"serum\s*uric\s*acid"],
        "unit": "mg/dL",
        "low": 3.5,
        "high": 7.2,
        "range_str": "3.5 – 7.2 mg/dL",
        "low_exp": "Low uric acid is rarely concerning.",
        "high_exp": "Elevated uric acid (hyperuricemia) can increase the risk of gout or kidney stones; review with a doctor.",
        "normal_exp": "Within typical adult uric acid limits.",
    },
    {
        "key": "egfr",
        "name": "Estimated GFR (eGFR – KFT)",
        "patterns": [r"\begfr\b", r"estimated\s*gfr", r"glomerular\s*filtration\s*rate"],
        "unit": "mL/min/1.73m²",
        "low": 60,
        "high": 200,
        "range_str": ">= 60 mL/min/1.73m²",
        "low_exp": "An eGFR below 60 may indicate reduced kidney filtration and should be reviewed with a doctor.",
        "high_exp": "Healthy filtration rate.",
        "normal_exp": "Within the normal adult kidney filtration range.",
    },
    {
        "key": "sodium",
        "name": "Serum Sodium (Electrolytes / KFT)",
        "patterns": [r"serum\s*sodium", r"\bsodium\b", r"\bna\+?\b"],
        "unit": "mEq/L",
        "low": 135,
        "high": 145,
        "range_str": "135 – 145 mEq/L",
        "low_exp": "Low sodium (hyponatremia) can relate to fluid imbalance or medications; review with a doctor.",
        "high_exp": "High sodium (hypernatremia) often relates to dehydration; review with a doctor.",
        "normal_exp": "Within normal adult serum sodium limits.",
    },
    {
        "key": "potassium",
        "name": "Serum Potassium (Electrolytes / KFT)",
        "patterns": [r"serum\s*potassium", r"\bpotassium\b"],
        "unit": "mEq/L",
        "low": 3.5,
        "high": 5.1,
        "range_str": "3.5 – 5.1 mEq/L",
        "low_exp": "Low potassium (hypokalemia) can cause muscle weakness or cramping; discuss with a physician.",
        "high_exp": "Elevated potassium (hyperkalemia) needs timely clinical review, especially with kidney disease or blood pressure medicines.",
        "normal_exp": "Within normal adult serum potassium limits.",
    },
]

# Localized strings for chatbot replies & disclaimers
LOCALIZED_COPY = {
    "en": {
        "disclaimer": "AI HealthMate provides general health information and symptom guidance—not a confirmed medical diagnosis. Always consult a qualified healthcare professional for medical advice.",
        "emergency_reply": (
            "⚠️ **URGENT MEDICAL ATTENTION ADVISED**\n\n"
            "Based on the symptoms you described, there are potential **emergency warning signs**. "
            "Please do not wait for further online assessment.\n\n"
            "- **Call your local emergency medical services immediately** (e.g., 108 / 112 / 911) or have someone take you to the nearest emergency room.\n"
            "- Do not drive yourself if you feel chest pain, severe shortness of breath, dizziness, or weakness.\n"
            "- Sit or rest in a comfortable position while waiting for emergency help."
        ),
        "greeting_reply": (
            "Hello! I'm **AI HealthMate**. Tell me how you're feeling today—for example, what symptoms you're noticing, "
            "how long they've lasted, and how intense they feel. You can also ask me about a medicine, explore a health condition, or upload a medical report."
        ),
        "symptom_intro": "Thank you for sharing how you're feeling. I've reviewed your symptoms and organized an initial assessment below.",
        "followup_intro": "To narrow this down more accurately, could you answer a couple of quick follow-up questions below? You can tap an option or reply in your own words.",
        "updated_intro": "I've updated your symptom assessment based on your edits. Here is the refreshed breakdown:",
        "medicine_intro": "Here is general educational information about **{name}**. Please note I cannot prescribe medicines or suggest dosage changes.",
        "disease_intro": "Here is an overview of **{name}** from the Disease Information Hub:",
        "unrecognized_reply": (
            "I want to make sure I understand you clearly. Could you describe the specific physical symptoms you're experiencing "
            "(for example: headache, fever, stomach pain, cough, dizziness, or rash), along with how long they've been present?"
        ),
    },
    "kn": {
        "disclaimer": "AI HealthMate ಸಾಮಾನ್ಯ ಆರೋಗ್ಯ ಮಾಹಿತಿ ಮತ್ತು ರೋಗಲಕ್ಷಣಗಳ ಮಾರ್ಗದರ್ಶನವನ್ನು ಮಾತ್ರ ನೀಡುತ್ತದೆ—ಇದು ವೈದ್ಯಕೀಯ ರೋಗನಿರ್ಣಯವಲ್ಲ. ದಯವಿಟ್ಟು ಅರ್ಹ ವೈದ್ಯರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "emergency_reply": (
            "⚠️ **ತುರ್ತು ವೈದ್ಯಕೀಯ ಸಹಾಯ ಅಗತ್ಯವಿದೆ**\n\n"
            "ನೀವು ವಿವರಿಸಿದ ರೋಗಲಕ್ಷಣಗಳಲ್ಲಿ **ತುರ್ತು ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು** ಕಂಡುಬಂದಿವೆ. ದಯವಿಟ್ಟು ತಕ್ಷಣ ವೈದ್ಯಕೀಯ ಸಹಾಯ ಪಡೆಯಿರಿ.\n\n"
            "- **ತಕ್ಷಣ ತುರ್ತು ಸೇವೆಗೆ ಕರೆ ಮಾಡಿ (108 / 112)** ಅಥವಾ ಹತ್ತಿರದ ಆಸ್ಪತ್ರೆಯ ತುರ್ತು ವಿಭಾಗಕ್ಕೆ ಹೋಗಿ.\n"
            "- ಎದೆ ನೋವು, ಉಸಿರಾಟದ ತೊಂದರೆ ಅಥವಾ ತಲೆಸುತ್ತು ಇದ್ದರೆ ನೀವೇ ವಾಹನ ಚಲಾಯಿಸಬೇಡಿ.\n"
            "- ಸಹಾಯ ಬರುವವರೆಗೆ ಶಾಂತವಾಗಿ ಕುಳಿತು ವಿಶ್ರಾಂತಿ ಪಡೆಯಿರಿ."
        ),
        "greeting_reply": (
            "ನಮಸ್ಕಾರ! ನಾನು **AI HealthMate**. ಇಂದು ನಿಮಗೆ ಹೇಗೆ ಅನಿಸುತ್ತಿದೆ ಎಂದು ತಿಳಿಸಿ—ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳು, ಅವು ಎಷ್ಟು ದಿನಗಳಿಂದ ಇವೆ ಎಂಬುದನ್ನು ಹಂಚಿಕೊಳ್ಳಿ. "
            "ನೀವು ಔಷಧಿ ಮಾಹಿತಿ, ಕಾಯಿಲೆಗಳ ವಿವರ ಅಥವಾ ವೈದ್ಯಕೀಯ ವರದಿ ವಿಶ್ಲೇಷಣೆಯನ್ನೂ ಕೇಳಬಹುದು."
        ),
        "symptom_intro": "ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳನ್ನು ಹಂಚಿಕೊಂಡಿದ್ದಕ್ಕೆ ಧನ್ಯವಾದಗಳು. ನಿಮ್ಮ ಮಾಹಿತಿಯ ಆಧಾರದ ಮೇಲೆ ಪ್ರಾಥಮಿಕ ವಿಶ್ಲೇಷಣೆಯನ್ನು ಕೆಳಗೆ ನೀಡಲಾಗಿದೆ.",
        "followup_intro": "ಇನ್ನಷ್ಟು ನಿಖರವಾದ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ, ದಯವಿಟ್ಟು ಕೆಳಗಿನ ಕೆಲವು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಿ:",
        "updated_intro": "ನಿಮ್ಮ ಬದಲಾವಣೆಗಳ ಆಧಾರದ ಮೇಲೆ ರೋಗಲಕ್ಷಣಗಳ ವಿಶ್ಲೇಷಣೆಯನ್ನು ನವೀಕರಿಸಲಾಗಿದೆ:",
        "medicine_intro": "**{name}** ಕುರಿತು ಸಾಮಾನ್ಯ ಮಾಹಿತಿ ಇಲ್ಲಿದೆ. ಗಮನಿಸಿ: ನಾನು ಔಷಧಿಗಳನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ ಅಥವಾ ಪ್ರಮಾಣವನ್ನು ಬದಲಾಯಿಸಲು ಸಲಹೆ ನೀಡುವುದಿಲ್ಲ.",
        "disease_intro": "**{name}** ಕುರಿತು ರೋಗ ಮಾಹಿತಿ ಕೇಂದ್ರದ ವಿವರ ಇಲ್ಲಿದೆ:",
        "unrecognized_reply": (
            "ನಿಮ್ಮ ಸಮಸ್ಯೆಯನ್ನು ಸರಿಯಾಗಿ ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು, ದಯವಿಟ್ಟು ನಿಮ್ಮ ರೋಗಲಕ್ಷಣಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ತಿಳಿಸಿ "
            "(ಉದಾಹರಣೆಗೆ: ತಲೆನೋವು, ಜ್ವರ, ಹೊಟ್ಟೆ ನೋವು, ಕೆಮ್ಮು, ತಲೆಸುತ್ತು) ಮತ್ತು ಅವು ಯಾವಾಗ ಪ್ರಾರಂಭವಾದವು."
        ),
    },
    "hi": {
        "disclaimer": "AI HealthMate केवल सामान्य स्वास्थ्य जानकारी और लक्षणों का मार्गदर्शन देता है—यह पक्का चिकित्सकीय निदान नहीं है। कृपया योग्य डॉक्टर से परामर्श लें।",
        "emergency_reply": (
            "⚠️ **तुरंत आपातकालीन चिकित्सा सहायता लें**\n\n"
            "आपके द्वारा बताए गए लक्षणों में **आपातकालीन चेतावनी के संकेत** शामिल हैं। कृपया ऑनलाइन जांच का इंतजार न करें।\n\n"
            "- **तुरंत आपातकालीन सेवा (108 / 112) पर कॉल करें** या नजदीकी अस्पताल के इमरजेंसी विभाग में जाएं।\n"
            "- यदि सीने में दर्द, सांस लेने में तकलीफ या चक्कर आ रहे हों तो खुद गाड़ी न चलाएं।\n"
            "- मदद आने तक आराम से बैठें या लेट जाएं।"
        ),
        "greeting_reply": (
            "नमस्ते! मैं **AI HealthMate** हूँ। बताइए आज आप कैसा महसूस कर रहे हैं—अपने लक्षण और वे कब से हैं, यह साझा करें। "
            "आप दवाइयों की जानकारी, बीमारियों के बारे में या मेडिकल रिपोर्ट का विश्लेषण भी पूछ सकते हैं।"
        ),
        "symptom_intro": "अपने लक्षण साझा करने के लिए धन्यवाद। मैंने आपके लक्षणों का विश्लेषण करके नीचे प्रारंभिक जानकारी तैयार की है।",
        "followup_intro": "बेहतर समझ के लिए, कृपया नीचे दिए गए कुछ छोटे सवालों के जवाब दें:",
        "updated_intro": "आपके बदलावों के आधार पर लक्षणों का विश्लेषण अपडेट कर दिया गया है:",
        "medicine_intro": "**{name}** के बारे में सामान्य जानकारी नीचे दी गई है। कृपया ध्यान दें कि मैं दवाई प्रिस्क्राइब या डोज़ बदलने की सलाह नहीं देता।",
        "disease_intro": "**{name}** के बारे में रोग जानकारी केंद्र का विवरण:",
        "unrecognized_reply": (
            "आपकी स्थिति को बेहतर समझने के लिए, कृपया अपने मुख्य लक्षण बताएं "
            "(जैसे: सिरदर्द, बुखार, पेट दर्द, खांसी, चक्कर आना) और यह भी बताएं कि ये कब से हैं।"
        ),
    },
    "hinglish": {
        "disclaimer": "AI HealthMate sirf general health information aur symptom guidance deta hai—yeh confirmed medical diagnosis nahi hai. Kripya qualified doctor se consult karein.",
        "emergency_reply": (
            "⚠️ **TURANT EMERGENCY MEDICAL HELP LEIN**\n\n"
            "Aapke bataye hue symptoms mein **emergency warning signs** dikh rahe hain. Kripya bilkul delay na karein.\n\n"
            "- **Turant local emergency services (108 / 112) par call karein** ya najdeeki hospital ke emergency room jayein.\n"
            "- Agar seene me dard, saans phoolna ya tez chakkar ho toh khud drive na karein.\n"
            "- Madad aane tak aaram se baithe rahein."
        ),
        "greeting_reply": (
            "Hello! Main **AI HealthMate** hoon. Batayein aaj aap kaisa feel kar rahe hain—apne symptoms aur woh kab se hain, yeh share karein. "
            "Aap medicine info, disease details, ya medical report analysis bhi pooch sakte hain."
        ),
        "symptom_intro": "Apne symptoms share karne ke liye shukriya. Maine aapke symptoms analyze karke neeche initial assessment taiyaar kiya hai.",
        "followup_intro": "Aur accurate guidance ke liye, please neeche diye gaye kuch quick follow-up questions ka jawab dein:",
        "updated_intro": "Aapke edits ke baad symptom assessment update kar diya gaya hai:",
        "medicine_intro": "**{name}** ke baare mein general information neeche di gayi hai. Note: Main medicine prescribe ya dosage change recommend nahi karta.",
        "disease_intro": "**{name}** ke baare mein Disease Info Hub se details:",
        "unrecognized_reply": (
            "Aapki problem achhe se samajhne ke liye, please apne specific symptoms batayein "
            "(jaise: headache, bukhar, pet dard, khansi, chakkar ya thakan) aur yeh kab se ho raha hai."
        ),
    },
}
