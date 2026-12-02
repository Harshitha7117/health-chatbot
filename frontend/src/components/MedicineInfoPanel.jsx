import React, { useEffect, useState } from 'react'
import { X, Pill, Search, AlertTriangle, MessageSquare, Loader2, ChevronLeft } from 'lucide-react'
import { searchMedicinesApi, formatApiError } from '../services/api'
import { getUiText } from '../utils/i18n'

export default function MedicineInfoPanel({ isOpen, onClose, onAskInChat, language = 'en' }) {
  const ui = getUiText(language)
  const [query, setQuery] = useState('')
  const [medicines, setMedicines] = useState([])
  const [selected, setSelected] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    if (!isOpen) return
    const timer = setTimeout(async () => {
      setLoading(true)
      setError('')
      try {
        const res = await searchMedicinesApi(query, language)
        setMedicines(res)
        if (selected) {
          const updated = res.find((m) => m.id === selected.id)
          if (updated) setSelected(updated)
        }
      } catch (err) {
        setError(formatApiError(err, language))
      } finally {
        setLoading(false)
      }
    }, 180)
    return () => clearTimeout(timer)
  }, [isOpen, query, language])

  if (!isOpen) return null

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      <div className="fixed inset-0 bg-slate-900/30 backdrop-blur-[1px]" onClick={onClose} />
      <div className="relative z-10 flex h-full w-full max-w-lg flex-col bg-white shadow-2xl animate-fade-slide-up">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-slate-200 px-5 py-4">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-50 text-emerald-600 border border-emerald-100">
              <Pill className="h-4 w-4" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-slate-900">{ui.medicine.title}</h2>
              <p className="text-xs text-slate-500">{ui.medicine.subtitle}</p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="flex h-8 w-8 items-center justify-center rounded-lg text-slate-400 hover:bg-slate-100 hover:text-slate-600"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {/* Search Bar */}
        {!selected && (
          <div className="border-b border-slate-100 px-5 py-3">
            <div className="relative">
              <Search className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder={ui.medicine.searchPlaceholder}
                className="w-full rounded-xl border border-slate-200 bg-slate-50/70 py-2 pl-9 pr-3 text-sm text-slate-800 focus:border-emerald-400 focus:bg-white focus:outline-none focus:ring-2 focus:ring-emerald-50"
              />
            </div>
          </div>
        )}

        {/* Content */}
        <div className="flex-1 overflow-y-auto p-5">
          {error && (
            <div className="mb-3 rounded-xl border border-rose-200 bg-rose-50 px-3 py-2 text-xs text-rose-700">
              {error}
            </div>
          )}

          {selected ? (
            <div className="space-y-4">
              <button
                type="button"
                onClick={() => setSelected(null)}
                className="inline-flex items-center gap-1 text-xs font-medium text-sky-700 hover:text-sky-800"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
                {ui.medicine.backBtn}
              </button>

              <div className="rounded-2xl border border-emerald-200/70 bg-emerald-50/30 p-4">
                <div className="flex items-start justify-between gap-2 flex-wrap">
                  <div>
                    <h3 className="text-lg font-semibold text-slate-900">{selected.name}</h3>
                    <p className="text-xs text-slate-500 mt-0.5">
                      {ui.medicine.generic} {selected.generic_name} · {selected.category}
                    </p>
                  </div>
                </div>
              </div>

              <Section title={ui.medicine.uses} items={selected.general_uses} />
              <Section title={ui.medicine.sideEffects} items={selected.common_side_effects} />
              <Section title={ui.medicine.precautions} items={selected.precautions} />
              <Section title={ui.medicine.interactions} items={selected.important_interactions} />
              <Section
                title={ui.medicine.consultDoctor}
                items={selected.when_to_consult_doctor}
                highlight
              />

              <div className="rounded-xl border border-amber-200 bg-amber-50/70 p-3 flex items-start gap-2 text-xs text-amber-900">
                <AlertTriangle className="h-4 w-4 shrink-0 text-amber-600 mt-0.5" />
                <span>{selected.disclaimer}</span>
              </div>

              {onAskInChat && (
                <button
                  type="button"
                  onClick={() => {
                    onAskInChat(`Tell me about ${selected.name}`)
                    onClose()
                  }}
                  className="flex w-full items-center justify-center gap-2 rounded-xl bg-sky-600 px-4 py-2.5 text-xs sm:text-sm font-medium text-white hover:bg-sky-700 transition"
                >
                  <MessageSquare className="h-4 w-4" />
                  {ui.medicine.shareInChat}
                </button>
              )}
            </div>
          ) : loading ? (
            <div className="flex items-center justify-center py-12 text-slate-400 gap-2 text-sm">
              <Loader2 className="h-4 w-4 animate-spin" />
              {ui.medicine.searching}
            </div>
          ) : medicines.length === 0 ? (
            <div className="py-12 text-center text-xs text-slate-400">{ui.medicine.noMatch}</div>
          ) : (
            <div className="space-y-2">
              {medicines.map((med) => (
                <button
                  key={med.id}
                  type="button"
                  onClick={() => setSelected(med)}
                  className="w-full rounded-xl border border-slate-200/80 bg-white p-3.5 text-left transition hover:border-emerald-300 hover:bg-emerald-50/20"
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-sm font-semibold text-slate-800">{med.name}</span>
                    <span className="rounded-full bg-slate-100 px-2 py-0.5 text-[10px] font-medium text-slate-600 shrink-0">
                      {med.category}
                    </span>
                  </div>
                  <p className="mt-1 text-xs text-slate-500 line-clamp-2">
                    {(med.general_uses || [])[0]}
                  </p>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

function Section({ title, items = [], highlight = false }) {
  if (!items || items.length === 0) return null
  return (
    <div
      className={`rounded-xl border p-3.5 ${highlight ? 'border-rose-200/80 bg-rose-50/40' : 'border-slate-200/70 bg-white'
        }`}
    >
      <h4
        className={`text-xs font-semibold uppercase tracking-wider mb-1.5 ${highlight ? 'text-rose-700' : 'text-slate-700'
          }`}
      >
        {title}
      </h4>
      <ul className="space-y-1 text-xs text-slate-600 leading-relaxed">
        {items.map((item, idx) => (
          <li key={idx} className="flex items-start gap-2">
            <span
              className={`mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full ${highlight ? 'bg-rose-500' : 'bg-emerald-500'
                }`}
            />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  )
}
