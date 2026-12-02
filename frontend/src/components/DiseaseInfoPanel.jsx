import React, { useEffect, useState } from 'react'
import { X, BookOpen, Search, Loader2, ChevronLeft, MessageSquare } from 'lucide-react'
import { searchDiseasesApi, formatApiError } from '../services/api'
import { getUiText } from '../utils/i18n'

export default function DiseaseInfoPanel({
  isOpen,
  initialQuery = '',
  language = 'en',
  onClose,
  onAskInChat,
}) {
  const ui = getUiText(language)
  const [query, setQuery] = useState('')
  const [diseases, setDiseases] = useState([])
  const [selected, setSelected] = useState(null)
  const [loading, setLoading] = useState(false)
  const [askingInChat, setAskingInChat] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    if (isOpen) {
      setQuery(initialQuery || '')
      setSelected(null)
    }
  }, [isOpen, initialQuery])

  useEffect(() => {
    if (!isOpen) return
    const timer = setTimeout(async () => {
      setLoading(true)
      setError('')
      try {
        const res = await searchDiseasesApi(query, language)
        setDiseases(res)
        if (initialQuery && res.length === 1) {
          setSelected(res[0])
        }
      } catch (err) {
        setError(formatApiError(err, language))
      } finally {
        setLoading(false)
      }
    }, 180)
    return () => clearTimeout(timer)
  }, [isOpen, query, initialQuery, language])

  if (!isOpen) return null

  return (
    <div className="fixed inset-0 z-50 flex justify-end">
      <div className="fixed inset-0 bg-slate-900/30 backdrop-blur-[1px]" onClick={onClose} />
      <div className="relative z-10 flex h-full w-full max-w-lg flex-col bg-white shadow-2xl animate-fade-slide-up">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-slate-200 px-5 py-4">
          <div className="flex items-center gap-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-cyan-50 text-cyan-700 border border-cyan-100">
              <BookOpen className="h-4 w-4" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-slate-900">{ui.disease.title}</h2>
              <p className="text-xs text-slate-500">{ui.disease.subtitle}</p>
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
                placeholder={ui.disease.searchPlaceholder}
                className="w-full rounded-xl border border-slate-200 bg-slate-50/70 py-2 pl-9 pr-3 text-sm text-slate-800 focus:border-cyan-400 focus:bg-white focus:outline-none focus:ring-2 focus:ring-cyan-50"
              />
            </div>
          </div>
        )}

        {/* Body */}
        <div className="flex-1 overflow-y-auto p-5">
          {error && (
            <div className="mb-3 rounded-xl border border-rose-200 bg-rose-50 px-3 py-2 text-xs text-rose-700">
              {error}
            </div>
          )}

          {selected ? (
            <div className="space-y-3.5">
              <button
                type="button"
                onClick={() => setSelected(null)}
                className="inline-flex items-center gap-1 text-xs font-medium text-sky-700 hover:text-sky-800"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
                {ui.disease.backBtn}
              </button>

              <div className="rounded-2xl border border-cyan-200/80 bg-cyan-50/40 p-4 space-y-1.5">
                <span className="inline-block rounded-full bg-cyan-100 px-2.5 py-0.5 text-[10px] font-semibold text-cyan-800">
                  {selected.category}
                </span>
                <h3 className="text-lg font-semibold text-slate-900">{selected.name}</h3>
                <p className="text-xs text-slate-600 leading-relaxed">{selected.overview}</p>
              </div>

              <InfoBlock title={ui.disease.causes} items={selected.causes} />
              <InfoBlock title={ui.disease.symptoms} items={selected.symptoms} />
              <InfoBlock title={ui.disease.riskFactors} items={selected.risk_factors} />
              <InfoBlock title={ui.disease.prevention} items={selected.prevention} />
              <InfoBlock title={ui.disease.treatment} items={selected.treatment_approaches} />
              <InfoBlock
                title={ui.disease.seekAttention}
                items={selected.when_to_seek_attention}
                urgent
              />

              {onAskInChat && (
                <button
                  type="button"
                  disabled={askingInChat}
                  onClick={async () => {
                    if (askingInChat) return
                    setAskingInChat(true)
                    setError('')
                    try {
                      const ok = await onAskInChat(`Tell me about ${selected.name}`)
                      if (ok !== false) {
                        onClose()
                      } else {
                        setError(ui.disease.sendFailed)
                      }
                    } catch (err) {
                      setError(formatApiError(err, language))
                    } finally {
                      setAskingInChat(false)
                    }
                  }}
                  className="flex w-full items-center justify-center gap-2 rounded-xl bg-sky-600 px-4 py-2.5 text-xs sm:text-sm font-medium text-white hover:bg-sky-700 transition disabled:opacity-60"
                >
                  {askingInChat ? (
                    <Loader2 className="h-4 w-4 animate-spin" />
                  ) : (
                    <MessageSquare className="h-4 w-4" />
                  )}
                  {askingInChat ? ui.disease.sendingToChat : ui.disease.discussInChat}
                </button>
              )}
            </div>
          ) : loading ? (
            <div className="flex items-center justify-center py-12 text-slate-400 gap-2 text-sm">
              <Loader2 className="h-4 w-4 animate-spin" />
              {ui.disease.loading}
            </div>
          ) : diseases.length === 0 ? (
            <div className="py-12 text-center text-xs text-slate-400">{ui.disease.noMatch}</div>
          ) : (
            <div className="space-y-2">
              {diseases.map((d) => (
                <button
                  key={d.id}
                  type="button"
                  onClick={() => setSelected(d)}
                  className="w-full rounded-xl border border-slate-200/80 bg-white p-3.5 text-left transition hover:border-cyan-300 hover:bg-cyan-50/20"
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-sm font-semibold text-slate-800">{d.name}</span>
                    <span className="rounded-full bg-slate-100 px-2 py-0.5 text-[10px] font-medium text-slate-600 shrink-0">
                      {d.category}
                    </span>
                  </div>
                  <p className="mt-1 text-xs text-slate-500 line-clamp-2">{d.overview}</p>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

function InfoBlock({ title, items = [], urgent = false }) {
  if (!items || items.length === 0) return null
  return (
    <div
      className={`rounded-xl border p-3.5 ${
        urgent ? 'border-rose-200 bg-rose-50/40' : 'border-slate-200/70 bg-white'
      }`}
    >
      <h4
        className={`text-xs font-semibold uppercase tracking-wider mb-1.5 ${
          urgent ? 'text-rose-700' : 'text-slate-700'
        }`}
      >
        {title}
      </h4>
      <ul className="space-y-1 text-xs text-slate-600 leading-relaxed">
        {items.map((item, i) => (
          <li key={i} className="flex items-start gap-2">
            <span
              className={`mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full ${
                urgent ? 'bg-rose-500' : 'bg-cyan-500'
              }`}
            />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  )
}
