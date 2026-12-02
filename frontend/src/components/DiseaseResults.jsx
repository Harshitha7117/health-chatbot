import React, { useState } from 'react'
import { Stethoscope, ChevronDown, ChevronUp, Info } from 'lucide-react'
import { getUiText } from '../utils/i18n'

const getLikelihoodStyle = (likelihood = '') => {
  const low = likelihood.toLowerCase()
  if (low.includes('higher') || low.includes('zyada') || low.includes('ಹೆಚ್ಚಿನ') || low.includes('अधिक')) {
    return 'bg-teal-50 text-teal-800 border-teal-200'
  }
  if (low.includes('moderate') || low.includes('ಮಧ್ಯಮ') || low.includes('मध्यम')) {
    return 'bg-sky-50 text-sky-800 border-sky-200'
  }
  return 'bg-slate-100 text-slate-600 border-slate-200'
}

export default function DiseaseResults({ conditions = [], language = 'en', onExploreDisease }) {
  const [expandedIdx, setExpandedIdx] = useState(0)
  const ui = getUiText(language)

  if (!conditions || conditions.length === 0) return null

  return (
    <div className="rounded-xl border border-slate-200/80 bg-white p-3.5 space-y-2.5">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5 text-xs font-semibold text-slate-700">
          <Stethoscope className="w-3.5 h-3.5 text-teal-600" />
          <span>{ui.conditions.title}</span>
        </div>
        <span className="text-[11px] text-slate-400">{ui.conditions.notDiagnosis}</span>
      </div>

      <div className="divide-y divide-slate-100">
        {conditions.map((cond, idx) => {
          const isOpen = expandedIdx === idx
          const badgeStyle = getLikelihoodStyle(cond.likelihood)

          return (
            <div key={cond.name} className="py-2.5 first:pt-1 last:pb-0">
              <button
                type="button"
                onClick={() => setExpandedIdx(isOpen ? -1 : idx)}
                className="w-full flex items-center justify-between gap-2 text-left group"
              >
                <div className="flex flex-wrap items-center gap-2 min-w-0">
                  <span className="text-xs sm:text-sm font-semibold text-slate-800 group-hover:text-sky-700 transition-colors">
                    {cond.name}
                  </span>
                  <span
                    className={`px-2 py-0.5 rounded-full text-[11px] font-medium border ${badgeStyle}`}
                  >
                    {cond.likelihood}
                  </span>
                </div>
                {isOpen ? (
                  <ChevronUp className="w-4 h-4 text-slate-400 shrink-0" />
                ) : (
                  <ChevronDown className="w-4 h-4 text-slate-400 shrink-0" />
                )}
              </button>

              {isOpen && (
                <div className="mt-2 space-y-2 text-xs text-slate-600 animate-fade-slide-up">
                  <p className="leading-relaxed">{cond.reasoning}</p>

                  {cond.matched_symptoms && cond.matched_symptoms.length > 0 && (
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="text-[11px] font-medium text-slate-500">
                        {ui.conditions.matched}
                      </span>
                      {cond.matched_symptoms.map((s) => (
                        <span
                          key={s}
                          className="px-2 py-0.5 rounded-md bg-teal-50/80 text-teal-800 text-[11px] font-medium"
                        >
                          {s}
                        </span>
                      ))}
                    </div>
                  )}

                  {cond.associated_symptoms && cond.associated_symptoms.length > 0 && (
                    <div className="flex flex-wrap items-center gap-1.5">
                      <span className="text-[11px] font-medium text-slate-500">
                        {ui.conditions.associated}
                      </span>
                      {cond.associated_symptoms.map((s) => (
                        <span
                          key={s}
                          className="px-2 py-0.5 rounded-md bg-slate-100 text-slate-600 text-[11px]"
                        >
                          {s}
                        </span>
                      ))}
                    </div>
                  )}

                  {onExploreDisease && (
                    <button
                      type="button"
                      onClick={() => onExploreDisease(cond.name.split('(')[0].trim())}
                      className="inline-flex items-center gap-1 text-[11px] font-medium text-sky-700 hover:text-sky-800 pt-0.5"
                    >
                      <Info className="w-3 h-3" />
                      {ui.conditions.learnMore}
                    </button>
                  )}
                </div>
              )}
            </div>
          )
        })}
      </div>
    </div>
  )
}
