import React from 'react'
import {
  HeartPulse,
  Volume2,
  Square,
  UserCheck,
  Pill,
  BookOpen,
  ShieldAlert,
} from 'lucide-react'
import SymptomTags from './SymptomTags'
import SeverityBadge from './SeverityBadge'
import FollowUpQuestions from './FollowUpQuestions'
import DiseaseResults from './DiseaseResults'
import SymptomRelationships from './SymptomRelationships'
import DoctorRecommendation from './DoctorRecommendation'
import ReportAnalysisCard from './ReportAnalysisCard'
import { getUiText } from '../utils/i18n'

function renderFormattedText(text) {
  if (!text) return null
  const lines = text.split('\n')

  return lines.map((line, idx) => {
    const trimmed = line.trim()
    if (!trimmed) return <div key={idx} className="h-2" />

    // Render **bold** inline segments safely
    const renderInline = (str) => {
      const parts = str.split(/(\*\*[^*]+\*\*)/g)
      return parts.map((part, i) => {
        if (part.startsWith('**') && part.endsWith('**')) {
          return (
            <strong key={i} className="font-semibold text-slate-900">
              {part.slice(2, -2)}
            </strong>
          )
        }
        return <React.Fragment key={i}>{part}</React.Fragment>
      })
    }

    if (trimmed.startsWith('• ') || trimmed.startsWith('- ')) {
      return (
        <div key={idx} className="flex items-start gap-2 pl-1">
          <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-teal-500" />
          <p className="text-sm leading-relaxed text-slate-700">{renderInline(trimmed.slice(2))}</p>
        </div>
      )
    }

    return (
      <p key={idx} className="text-sm leading-relaxed text-slate-700">
        {renderInline(trimmed)}
      </p>
    )
  })
}

export default function ChatMessage({
  message,
  language = 'en',
  isLatest,
  symptomCatalog = [],
  speakingMessageId,
  onToggleSpeak,
  isSpeaking: isSpeakingProp,
  onSpeak,
  onStopSpeaking,
  onSelectFollowUp,
  onUpdateSymptoms,
  onExploreDisease,
  disabled,
}) {
  const isUser = message.role === 'user'
  const payload = message.payload || {}
  const ui = getUiText(language)
  const isSpeaking =
    typeof isSpeakingProp === 'boolean'
      ? isSpeakingProp
      : Boolean(speakingMessageId && speakingMessageId === message.id)

  if (isUser) {
    return (
      <div className="flex justify-end animate-fade-slide-up">
        <div className="max-w-[85%] sm:max-w-[72%] rounded-2xl rounded-br-md bg-sky-100/90 border border-sky-200/70 px-4 py-2.5 text-sm text-slate-800 shadow-[0_1px_2px_rgba(0,0,0,0.03)]">
          <p className="whitespace-pre-wrap leading-relaxed">{message.content}</p>
        </div>
      </div>
    )
  }

  const isEmergency = Boolean(payload.is_emergency)
  const med = payload.medicine_info
  const disease = payload.disease_info
  const reportAnalysis = payload.report_analysis
  const profileNotes = payload.profile_considerations || []

  return (
    <div className="flex items-start gap-3 animate-fade-slide-up">
      {/* Small AI Avatar */}
      <div
        className={`mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-xl text-white shadow-sm ${isEmergency
          ? 'bg-rose-600'
          : 'bg-gradient-to-br from-sky-500 to-teal-500'
          }`}
      >
        {isEmergency ? <ShieldAlert className="h-4 w-4" /> : <HeartPulse className="h-4 w-4" />}
      </div>

      {/* AI Message Bubble */}
      <div
        className={`min-w-0 flex-1 max-w-[92%] sm:max-w-[85%] rounded-2xl rounded-tl-md border bg-white px-4 py-3.5 shadow-[0_1px_3px_rgba(15,23,42,0.04)] space-y-3.5 ${isEmergency ? 'border-rose-300 ring-1 ring-rose-100' : 'border-slate-200/80'
          }`}
      >
        {/* Top bar inside AI bubble: label + TTS control */}
        <div className="flex items-center justify-between gap-2">
          <span
            className={`text-xs font-semibold ${isEmergency ? 'text-rose-700' : 'text-teal-700'
              }`}
          >
            {isEmergency ? ui.chat.emergencyLabel : ui.chat.aiLabel}
          </span>

          <div className="flex items-center gap-1">
            {isSpeaking ? (
              <button
                type="button"
                onClick={() => (onToggleSpeak ? onToggleSpeak(message) : onStopSpeaking?.())}
                className="inline-flex items-center gap-1 rounded-lg bg-rose-50 border border-rose-200 px-2 py-0.5 text-[11px] font-medium text-rose-700 hover:bg-rose-100 transition"
              >
                <Square className="h-2.5 w-2.5 fill-current" />
                {ui.chat.stopSpeaking}
              </button>
            ) : (
              <button
                type="button"
                onClick={() =>
                  onToggleSpeak ? onToggleSpeak(message) : onSpeak?.(message.id, message.content)
                }
                title={ui.chat.listen}
                className="inline-flex items-center gap-1 rounded-lg px-2 py-0.5 text-[11px] font-medium text-slate-400 hover:bg-slate-100 hover:text-slate-700 transition"
              >
                <Volume2 className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">{ui.chat.listen}</span>
              </button>
            )}
          </div>
        </div>

        {/* Main formatted text */}
        <div className="space-y-1">{renderFormattedText(message.content)}</div>

        {/* Emergency or Normal Severity Badge (Feature 5) */}
        {payload.severity_assessment && (
          <SeverityBadge severity={payload.severity_assessment} language={language} />
        )}

        {/* Extracted Symptom Tags with inline correction (Feature 1) */}
        {Array.isArray(payload.extracted_symptoms) && payload.extracted_symptoms.length > 0 && (
          <SymptomTags
            symptoms={payload.extracted_symptoms}
            duration={payload.duration}
            reportedSeverity={payload.reported_severity}
            catalog={symptomCatalog}
            language={language}
            editable={isLatest && !disabled && !isEmergency}
            onUpdateSymptoms={onUpdateSymptoms}
            disabled={disabled}
          />
        )}

        {/* Follow-up Questions with selectable answer buttons — latest assistant message only (Feature 3) */}
        {isLatest &&
          Array.isArray(payload.follow_up_questions) &&
          payload.follow_up_questions.length > 0 && (
            <FollowUpQuestions
              questions={payload.follow_up_questions}
              language={language}
              onSelectAnswer={onSelectFollowUp}
              disabled={disabled}
            />
          )}

        {/* Possible Health Conditions (Feature 2) */}
        {Array.isArray(payload.possible_conditions) && payload.possible_conditions.length > 0 && (
          <DiseaseResults
            conditions={payload.possible_conditions}
            language={language}
            onExploreDisease={onExploreDisease}
          />
        )}

        {/* Symptom Relationships Summary (Feature 4) */}
        {payload.symptom_relationships && (
          <SymptomRelationships relationships={payload.symptom_relationships} language={language} />
        )}

        {/* Doctor Consultation Recommendation (Feature 11) */}
        {payload.doctor_recommendation && (
          <DoctorRecommendation recommendation={payload.doctor_recommendation} language={language} />
        )}

        {/* Health Profile Personalized Considerations (Feature 12) */}
        {profileNotes.length > 0 && (
          <div className="rounded-xl border border-sky-100 bg-sky-50/40 p-3 space-y-1.5">
            <div className="flex items-center gap-1.5 text-xs font-semibold text-sky-800">
              <UserCheck className="h-3.5 w-3.5 text-sky-600" />
              <span>{ui.chat.profileNotesTitle}</span>
            </div>
            <ul className="space-y-1 text-xs text-slate-600">
              {profileNotes.map((note, idx) => (
                <li key={idx} className="flex items-start gap-2">
                  <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-500" />
                  <span>{note}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* Medical Report Analysis in chat (Feature 6) */}
        {reportAnalysis && <ReportAnalysisCard analysis={reportAnalysis} language={language} />}

        {/* In-chat Medicine Information Card (Feature 9) */}
        {med && (
          <div className="rounded-xl border border-emerald-200/80 bg-emerald-50/30 p-3.5 space-y-2.5 text-xs text-slate-700">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <div className="flex items-center gap-2">
                <Pill className="h-4 w-4 text-emerald-600" />
                <h4 className="text-sm font-semibold text-slate-900">{med.name}</h4>
              </div>
              <span className="rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-medium text-emerald-800">
                {med.category}
              </span>
            </div>

            <div>
              <p className="font-semibold text-slate-800 mb-1">{ui.medicine.uses}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(med.general_uses || []).map((u, i) => <li key={i}>{u}</li>)}
              </ul>
            </div>
            <div>
              <p className="font-semibold text-slate-800 mb-1">{ui.medicine.sideEffects}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(med.common_side_effects || []).map((u, i) => <li key={i}>{u}</li>)}
              </ul>
            </div>
            <div>
              <p className="font-semibold text-slate-800 mb-1">{ui.medicine.precautions}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(med.precautions || []).map((u, i) => <li key={i}>{u}</li>)}
              </ul>
            </div>
            <div>
              <p className="font-semibold text-slate-800 mb-1">{ui.medicine.interactions}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(med.important_interactions || []).map((u, i) => <li key={i}>{u}</li>)}
              </ul>
            </div>
            <div>
              <p className="font-semibold text-slate-800 mb-1">{ui.medicine.consultDoctor}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(med.when_to_consult_doctor || []).map((u, i) => <li key={i}>{u}</li>)}
              </ul>
            </div>
            <p className="rounded-lg bg-white/80 border border-emerald-200/60 p-2 text-[11px] text-slate-500">
              {med.disclaimer}
            </p>
          </div>
        )}

        {/* In-chat Disease Info Card (Feature 10) */}
        {disease && (
          <div className="rounded-xl border border-cyan-200/80 bg-cyan-50/30 p-3.5 space-y-2.5 text-xs text-slate-700">
            <div className="flex items-center justify-between gap-2 flex-wrap">
              <div className="flex items-center gap-2">
                <BookOpen className="h-4 w-4 text-cyan-700" />
                <h4 className="text-sm font-semibold text-slate-900">{disease.name}</h4>
              </div>
              <span className="rounded-full bg-cyan-100 px-2.5 py-0.5 text-[11px] font-medium text-cyan-800">
                {disease.category}
              </span>
            </div>
            <p className="leading-relaxed">{disease.overview}</p>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <div>
                <p className="font-semibold text-slate-800 mb-1">{ui.disease.symptoms}</p>
                <ul className="list-disc pl-4 space-y-0.5">
                  {(disease.symptoms || []).map((s, i) => <li key={i}>{s}</li>)}
                </ul>
              </div>
              <div>
                <p className="font-semibold text-slate-800 mb-1">{ui.disease.prevention}</p>
                <ul className="list-disc pl-4 space-y-0.5">
                  {(disease.prevention || []).map((s, i) => <li key={i}>{s}</li>)}
                </ul>
              </div>
            </div>
            <div>
              <p className="font-semibold text-rose-700 mb-1">{ui.disease.seekAttention}</p>
              <ul className="list-disc pl-4 space-y-0.5">
                {(disease.when_to_seek_attention || []).map((s, i) => <li key={i}>{s}</li>)}
              </ul>
            </div>
          </div>
        )}

        {/* Footer Disclaimer */}
        {payload.disclaimer && !reportAnalysis && (
          <p className="border-t border-slate-100 pt-2 text-[11px] text-slate-400 leading-relaxed">
            {payload.disclaimer}
          </p>
        )}
      </div>
    </div>
  )
}
