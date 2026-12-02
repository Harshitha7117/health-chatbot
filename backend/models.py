from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class ExtractedSymptom(BaseModel):
    id: str
    label: str
    category: str = "General"
    severity: Optional[str] = None
    duration: Optional[str] = None


class FollowUpQuestion(BaseModel):
    id: str
    question: str
    options: List[str] = Field(default_factory=list)
    field: str = "general"


class PossibleCondition(BaseModel):
    name: str
    likelihood: str  # "Higher possibility" | "Moderate" | "Low"
    reasoning: str
    associated_symptoms: List[str] = Field(default_factory=list)
    matched_symptoms: List[str] = Field(default_factory=list)


class SymptomCluster(BaseModel):
    primary: str
    connected: List[str] = Field(default_factory=list)
    clinical_meaning: str


class SymptomRelationshipSummary(BaseModel):
    summary: str
    clusters: List[SymptomCluster] = Field(default_factory=list)
    commonly_associated: List[str] = Field(default_factory=list)
    combination_impact: str = ""


class SeverityAssessment(BaseModel):
    level: str  # "Low" | "Moderate" | "High" | "Emergency"
    color: str  # "green" | "yellow" | "orange" | "red"
    explanation: str
    immediate_actions: List[str] = Field(default_factory=list)


class DoctorRecommendation(BaseModel):
    recommended: bool
    specialty: str
    urgency: str
    reason: str
    emergency_override: bool = False


class MedicineInfo(BaseModel):
    id: str
    name: str
    generic_name: str
    category: str
    general_uses: List[str]
    common_side_effects: List[str]
    precautions: List[str]
    important_interactions: List[str]
    when_to_consult_doctor: List[str]
    disclaimer: str


class DiseaseInfo(BaseModel):
    id: str
    name: str
    category: str
    overview: str
    causes: List[str]
    symptoms: List[str]
    risk_factors: List[str]
    prevention: List[str]
    treatment_approaches: List[str]
    when_to_seek_attention: List[str]


class HealthProfileIn(BaseModel):
    consent_given: bool = False
    name: Optional[str] = ""
    age: Optional[str] = ""
    gender: Optional[str] = ""
    existing_conditions: List[str] = Field(default_factory=list)
    allergies: List[str] = Field(default_factory=list)
    current_medications: List[str] = Field(default_factory=list)
    medical_history: Optional[str] = ""


class HealthProfileOut(HealthProfileIn):
    updated_at: Optional[str] = None


class ChatRequest(BaseModel):
    session_id: Optional[str] = None
    message: str = Field(..., max_length=4000)
    language: str = "en"  # en | kn | hi | hinglish
    profile_context: Optional[HealthProfileIn] = None
    question_id: Optional[str] = None
    follow_up_field: Optional[str] = None
    follow_up_answer: Optional[str] = None


class SessionLanguageUpdate(BaseModel):
    language: str = Field(default="en", max_length=32)


class SymptomUpdateRequest(BaseModel):
    session_id: str
    symptoms: List[str]
    duration: Optional[str] = None
    severity_hint: Optional[str] = None
    language: str = "en"
    profile_context: Optional[HealthProfileIn] = None


class LabTestResult(BaseModel):
    name: str
    observed_value: str
    unit: str
    reference_range: str
    status: str  # "Normal" | "High" | "Low" | "Borderline"
    explanation: str


class ReportAnalysisOut(BaseModel):
    id: Optional[str] = None
    session_id: Optional[str] = None
    filename: str
    file_type: str
    extracted_summary: str
    ai_explanation: Optional[str] = None
    pages_processed: Optional[int] = None
    tests: List[LabTestResult] = Field(default_factory=list)
    abnormal_values: List[LabTestResult] = Field(default_factory=list)
    key_findings: List[str] = Field(default_factory=list)
    extraction_notes: Optional[str] = None
    disclaimer: str
    created_at: Optional[str] = None


class ChatResponse(BaseModel):
    session_id: str
    session_title: str
    message_id: str
    language: str
    reply: str
    is_emergency: bool = False
    extracted_symptoms: List[ExtractedSymptom] = Field(default_factory=list)
    duration: Optional[str] = None
    reported_severity: Optional[str] = None
    follow_up_questions: List[FollowUpQuestion] = Field(default_factory=list)
    possible_conditions: List[PossibleCondition] = Field(default_factory=list)
    symptom_relationships: Optional[SymptomRelationshipSummary] = None
    severity_assessment: Optional[SeverityAssessment] = None
    doctor_recommendation: Optional[DoctorRecommendation] = None
    medicine_info: Optional[MedicineInfo] = None
    disease_info: Optional[DiseaseInfo] = None
    profile_considerations: List[str] = Field(default_factory=list)
    assessment_saved_id: Optional[str] = None
    disclaimer: str = ""
    timestamp: str


class SymptomHistoryItem(BaseModel):
    id: str
    session_id: Optional[str] = None
    timestamp: str
    symptoms: List[str]
    duration: Optional[str] = None
    severity: str
    severity_color: str
    possible_conditions: List[Dict[str, Any]]
    doctor_recommendation: Optional[Dict[str, Any]] = None
    summary: str

