import React from 'react'
import { UserRoundCheck, CalendarClock, Siren } from 'lucide-react'
import { getUiText } from '../utils/i18n'

export default function DoctorRecommendation({ recommendation, language = 'en' }) {
  if (!recommendation) return null

  const ui = getUiText(language)
  const isEmergency = recommendation.emergency_override

  return (
    <div
      className={`rounded-xl border p-3.5 ${
        isEmergency
          ? 'bg-red-50 border-red-300'
          : 'bg-gradient-to-br from-sky-50/70 to-teal-50/50 border-sky-200/80'
      }`}
    >
      <div className="flex items-start justify-between gap-3">
        <div className="flex items-start gap-2.5">
          <div
            className={`w-8 h-8 rounded-lg flex items-center justify-center shrink-0 ${
              isEmergency ? 'bg-red-600 text-white' : 'bg-sky-600 text-white'
            }`}
          >
            {isEmergency ? <Siren className="w-4 h-4" /> : <UserRoundCheck className="w-4 h-4" />}
          </div>
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <h4
                className={`text-xs sm:text-sm font-semibold ${
                  isEmergency ? 'text-red-900' : 'text-slate-800'
                }`}
              >
                {isEmergency ? ui.doctor.emergencyTitle : ui.doctor.title}
              </h4>
              <span
                className={`px-2 py-0.5 rounded-full text-[11px] font-medium ${
                  isEmergency
                    ? 'bg-red-600 text-white'
                    : recommendation.recommended
                    ? 'bg-teal-100 text-teal-800'
                    : 'bg-slate-100 text-slate-600'
                }`}
              >
                {isEmergency
                  ? ui.doctor.immediateAction
                  : recommendation.recommended
                  ? ui.doctor.recommended
                  : ui.doctor.optionalVisit}
              </span>
            </div>

            <div className="mt-2 grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
              <div className="bg-white/80 rounded-lg px-2.5 py-1.5 border border-slate-200/60">
                <span className="block text-[10px] uppercase tracking-wider text-slate-400 font-semibold">
                  {ui.doctor.specialty}
                </span>
                <span className="font-semibold text-slate-800">{recommendation.specialty}</span>
              </div>
              <div className="bg-white/80 rounded-lg px-2.5 py-1.5 border border-slate-200/60">
                <span className="flex items-center gap-1 text-[10px] uppercase tracking-wider text-slate-400 font-semibold">
                  <CalendarClock className="w-3 h-3" />
                  {ui.doctor.urgency}
                </span>
                <span
                  className={`font-semibold ${isEmergency ? 'text-red-700' : 'text-slate-800'}`}
                >
                  {recommendation.urgency}
                </span>
              </div>
            </div>

            <p
              className={`mt-2 text-xs leading-relaxed ${
                isEmergency ? 'text-red-900 font-medium' : 'text-slate-600'
              }`}
            >
              {recommendation.reason}
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
