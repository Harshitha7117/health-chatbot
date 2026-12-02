import React, { useState } from 'react'
import { GitBranch, ArrowRight, ChevronDown, ChevronUp } from 'lucide-react'
import { getUiText } from '../utils/i18n'

export default function SymptomRelationships({ relationships, language = 'en' }) {
  const [open, setOpen] = useState(true)
  const ui = getUiText(language)

  if (!relationships) return null

  return (
    <div className="rounded-xl border border-teal-100 bg-teal-50/35 p-3.5">
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        className="w-full flex items-center justify-between gap-2 text-left"
      >
        <div className="flex items-center gap-1.5 text-xs font-semibold text-teal-800">
          <GitBranch className="w-3.5 h-3.5 text-teal-600" />
          <span>{ui.relationships.title}</span>
        </div>
        {open ? (
          <ChevronUp className="w-4 h-4 text-teal-600" />
        ) : (
          <ChevronDown className="w-4 h-4 text-teal-600" />
        )}
      </button>

      {open && (
        <div className="mt-2.5 space-y-2.5 text-xs text-slate-700 animate-fade-slide-up">
          <p className="leading-relaxed">{relationships.summary}</p>

          {relationships.clusters && relationships.clusters.length > 0 && (
            <div className="space-y-2">
              {relationships.clusters.map((cluster, idx) => (
                <div
                  key={idx}
                  className="bg-white/90 rounded-lg border border-teal-100 p-2.5 space-y-1.5"
                >
                  <div className="flex flex-wrap items-center gap-1.5">
                    <span className="px-2 py-0.5 rounded-full bg-sky-100 text-sky-900 font-medium text-[11px]">
                      {cluster.primary}
                    </span>
                    {cluster.connected && cluster.connected.length > 0 && (
                      <>
                        <ArrowRight className="w-3 h-3 text-teal-500 shrink-0" />
                        {cluster.connected.map((conn) => (
                          <span
                            key={conn}
                            className="px-2 py-0.5 rounded-full bg-teal-50 text-teal-800 border border-teal-200/70 font-medium text-[11px]"
                          >
                            {conn}
                          </span>
                        ))}
                      </>
                    )}
                  </div>
                  <p className="text-[11px] text-slate-600 leading-relaxed">
                    {cluster.clinical_meaning}
                  </p>
                </div>
              ))}
            </div>
          )}

          {relationships.commonly_associated && relationships.commonly_associated.length > 0 && (
            <div className="flex flex-wrap items-center gap-1.5 pt-0.5">
              <span className="text-[11px] font-medium text-slate-500">
                {ui.relationships.watchFor}
              </span>
              {relationships.commonly_associated.map((sym) => (
                <span
                  key={sym}
                  className="px-2 py-0.5 rounded-full bg-white border border-slate-200 text-slate-600 text-[11px]"
                >
                  {sym}
                </span>
              ))}
            </div>
          )}

          {relationships.combination_impact && (
            <p className="text-[11px] text-slate-500 italic">{relationships.combination_impact}</p>
          )}
        </div>
      )}
    </div>
  )
}
