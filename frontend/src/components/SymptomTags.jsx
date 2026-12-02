import React, { useState } from 'react'
import { Tag, Plus, X, Edit3, Check, Clock, Activity } from 'lucide-react'
import { getUiText } from '../utils/i18n'

export default function SymptomTags({
  symptoms = [],
  duration,
  reportedSeverity,
  catalog = [],
  language = 'en',
  editable = true,
  onUpdateSymptoms,
  disabled = false,
}) {
  const ui = getUiText(language)
  const [editing, setEditing] = useState(false)
  const [draftSymptoms, setDraftSymptoms] = useState(symptoms.map((s) => s.label))
  const [draftDuration, setDraftDuration] = useState(duration || '')
  const [draftSeverity, setDraftSeverity] = useState(reportedSeverity || '')
  const [newSymptom, setNewSymptom] = useState('')

  if (!symptoms || symptoms.length === 0) return null

  const startEditing = () => {
    setDraftSymptoms(symptoms.map((s) => s.label))
    setDraftDuration(duration || '')
    setDraftSeverity(reportedSeverity || '')
    setEditing(true)
  }

  const handleAdd = (labelToAdd) => {
    const cleaned = (labelToAdd || newSymptom).trim()
    if (!cleaned) return
    if (!draftSymptoms.some((s) => s.toLowerCase() === cleaned.toLowerCase())) {
      setDraftSymptoms((prev) => [...prev, cleaned])
    }
    setNewSymptom('')
  }

  const handleRemove = (label) => {
    setDraftSymptoms((prev) => prev.filter((s) => s !== label))
  }

  const handleSave = () => {
    if (draftSymptoms.length === 0) return
    setEditing(false)
    onUpdateSymptoms?.({
      symptoms: draftSymptoms,
      duration: draftDuration,
      severityHint: draftSeverity,
    })
  }

  const filteredSuggestions = newSymptom.trim()
    ? catalog
      .filter(
        (c) =>
          c.label.toLowerCase().includes(newSymptom.trim().toLowerCase()) &&
          !draftSymptoms.some((d) => d.toLowerCase() === c.label.toLowerCase())
      )
      .slice(0, 5)
    : []

  return (
    <div className="rounded-xl border border-slate-200/80 bg-slate-50/70 p-3">
      <div className="flex items-center justify-between gap-2 mb-2">
        <div className="flex items-center gap-1.5 text-xs font-semibold text-slate-600">
          <Tag className="w-3.5 h-3.5 text-sky-600" />
          <span>{ui.symptoms.title}</span>
        </div>
        {editable && !editing && onUpdateSymptoms && (
          <button
            type="button"
            disabled={disabled}
            onClick={startEditing}
            className="inline-flex items-center gap-1 text-[11px] font-medium text-sky-700 hover:text-sky-800 hover:bg-sky-50 px-2 py-0.5 rounded-lg transition-colors disabled:opacity-50"
          >
            <Edit3 className="w-3 h-3" />
            {ui.symptoms.correctBtn}
          </button>
        )}
      </div>

      {!editing ? (
        <div className="space-y-2">
          <div className="flex flex-wrap gap-1.5">
            {symptoms.map((sym) => (
              <span
                key={sym.id || sym.label}
                className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium bg-white text-sky-800 border border-sky-200/80 shadow-2xs"
              >
                <span className="w-1.5 h-1.5 rounded-full bg-teal-500" />
                {sym.label}
              </span>
            ))}
          </div>

          {(duration || reportedSeverity) && (
            <div className="flex flex-wrap gap-3 pt-1 text-[11px] text-slate-500">
              {duration && (
                <span className="inline-flex items-center gap-1">
                  <Clock className="w-3 h-3 text-slate-400" />
                  {ui.symptoms.duration}: <strong className="text-slate-700 font-medium">{duration}</strong>
                </span>
              )}
              {reportedSeverity && (
                <span className="inline-flex items-center gap-1">
                  <Activity className="w-3 h-3 text-slate-400" />
                  {ui.symptoms.intensity}: <strong className="text-slate-700 font-medium">{reportedSeverity}</strong>
                </span>
              )}
            </div>
          )}
        </div>
      ) : (
        <div className="space-y-3 animate-fade-slide-up">
          <div className="flex flex-wrap gap-1.5">
            {draftSymptoms.map((label) => (
              <span
                key={label}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs font-medium bg-sky-50 text-sky-800 border border-sky-200"
              >
                {label}
                <button
                  type="button"
                  onClick={() => handleRemove(label)}
                  className="text-sky-500 hover:text-red-600 transition-colors"
                  aria-label={`Remove ${label}`}
                >
                  <X className="w-3 h-3" />
                </button>
              </span>
            ))}
          </div>

          <div className="relative">
            <div className="flex gap-1.5">
              <input
                type="text"
                value={newSymptom}
                onChange={(e) => setNewSymptom(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    e.preventDefault()
                    handleAdd()
                  }
                }}
                placeholder={ui.symptoms.addPlaceholder}
                className="flex-1 text-xs px-2.5 py-1.5 rounded-lg border border-slate-200 bg-white focus:outline-none focus:border-sky-400"
              />
              <button
                type="button"
                onClick={() => handleAdd()}
                className="px-2.5 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-medium inline-flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                {ui.symptoms.addBtn}
              </button>
            </div>
            {filteredSuggestions.length > 0 && (
              <div className="mt-1 flex flex-wrap gap-1">
                {filteredSuggestions.map((s) => (
                  <button
                    key={s.id}
                    type="button"
                    onClick={() => handleAdd(s.label)}
                    className="text-[11px] px-2 py-0.5 rounded-full bg-white border border-slate-200 hover:border-sky-300 hover:text-sky-700 text-slate-600"
                  >
                    + {s.label}
                  </button>
                ))}
              </div>
            )}
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div>
              <label className="block text-[11px] text-slate-500 mb-1">{ui.symptoms.duration}</label>
              <select
                value={draftDuration}
                onChange={(e) => setDraftDuration(e.target.value)}
                className="w-full text-xs px-2.5 py-1.5 rounded-lg border border-slate-200 bg-white focus:outline-none focus:border-sky-400"
              >
                <option value="">{ui.symptoms.notSpecified}</option>
                {ui.symptoms.durations.map((d) => (
                  <option key={d.value} value={d.value}>
                    {d.label}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-[11px] text-slate-500 mb-1">{ui.symptoms.intensity}</label>
              <select
                value={draftSeverity}
                onChange={(e) => setDraftSeverity(e.target.value)}
                className="w-full text-xs px-2.5 py-1.5 rounded-lg border border-slate-200 bg-white focus:outline-none focus:border-sky-400"
              >
                <option value="">{ui.symptoms.notSpecified}</option>
                {ui.symptoms.intensities.map((it) => (
                  <option key={it.value} value={it.value}>
                    {it.label}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div className="flex items-center justify-end gap-2 pt-1">
            <button
              type="button"
              onClick={() => setEditing(false)}
              className="px-2.5 py-1 rounded-lg text-xs text-slate-600 hover:bg-slate-200/70"
            >
              {ui.symptoms.cancel}
            </button>
            <button
              type="button"
              disabled={draftSymptoms.length === 0 || disabled}
              onClick={handleSave}
              className="inline-flex items-center gap-1 px-3 py-1 rounded-lg text-xs font-medium bg-sky-600 hover:bg-sky-700 text-white disabled:opacity-50"
            >
              <Check className="w-3.5 h-3.5" />
              {ui.symptoms.reanalyze}
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
