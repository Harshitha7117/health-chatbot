import React, { useState, useEffect } from 'react'
import { X, UserCircle2, ShieldCheck, Save, Trash2, Check } from 'lucide-react'
import { saveHealthProfile, deleteHealthProfile, formatApiError } from '../services/api'
import { getUiText } from '../utils/i18n'

const toList = (str) =>
  str
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean)

export default function HealthProfileModal({
  isOpen,
  onClose,
  profile,
  language = 'en',
  onProfileSaved,
}) {
  const ui = getUiText(language)
  const [consentGiven, setConsentGiven] = useState(false)
  const [name, setName] = useState('')
  const [age, setAge] = useState('')
  const [gender, setGender] = useState('')
  const [conditionsText, setConditionsText] = useState('')
  const [allergiesText, setAllergiesText] = useState('')
  const [medicationsText, setMedicationsText] = useState('')
  const [medicalHistory, setMedicalHistory] = useState('')
  const [saving, setSaving] = useState(false)
  const [statusMsg, setStatusMsg] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    if (isOpen && profile) {
      setConsentGiven(Boolean(profile.consent_given))
      setName(profile.name || '')
      setAge(profile.age || '')
      setGender(profile.gender || '')
      setConditionsText((profile.existing_conditions || []).join(', '))
      setAllergiesText((profile.allergies || []).join(', '))
      setMedicationsText((profile.current_medications || []).join(', '))
      setMedicalHistory(profile.medical_history || '')
      setStatusMsg('')
      setError('')
    }
  }, [isOpen, profile])

  if (!isOpen) return null

  const handleSave = async (e) => {
    e.preventDefault()
    setError('')
    setStatusMsg('')

    if (!consentGiven) {
      setError(ui.profile.consentError)
      return
    }

    setSaving(true)
    const payload = {
      consent_given: true,
      name: name.trim(),
      age: age.trim(),
      gender,
      existing_conditions: toList(conditionsText),
      allergies: toList(allergiesText),
      current_medications: toList(medicationsText),
      medical_history: medicalHistory.trim(),
    }

    try {
      const saved = await saveHealthProfile(payload)
      onProfileSaved?.(saved)
      setStatusMsg(ui.profile.savedMsg)
    } catch (err) {
      setError(formatApiError(err, language))
    } finally {
      setSaving(false)
    }
  }

  const handleClear = async () => {
    setError('')
    try {
      await deleteHealthProfile()
      const empty = {
        consent_given: false,
        name: '',
        age: '',
        gender: '',
        existing_conditions: [],
        allergies: [],
        current_medications: [],
        medical_history: '',
      }
      onProfileSaved?.(empty)
      setConsentGiven(false)
      setName('')
      setAge('')
      setGender('')
      setConditionsText('')
      setAllergiesText('')
      setMedicationsText('')
      setMedicalHistory('')
      setStatusMsg(ui.profile.deletedMsg)
    } catch (err) {
      setError(formatApiError(err, language))
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-slate-900/35 backdrop-blur-[1px]">
      <div className="w-full max-w-lg bg-white h-full shadow-2xl flex flex-col animate-fade-slide-up">
        <div className="flex items-center justify-between px-5 py-4 border-b border-slate-100">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-sky-50 text-sky-600 flex items-center justify-center">
              <UserCircle2 className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-slate-900">{ui.profile.title}</h2>
              <p className="text-xs text-slate-500">{ui.profile.subtitle}</p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <form onSubmit={handleSave} className="flex-1 overflow-y-auto p-5 space-y-4">
          {/* Consent Box */}
          <div className="rounded-xl border border-teal-200 bg-teal-50/50 p-3.5 space-y-2">
            <div className="flex items-center gap-2 text-xs font-semibold text-teal-800">
              <ShieldCheck className="w-4 h-4 text-teal-600" />
              <span>{ui.profile.privacyTitle}</span>
            </div>
            <p className="text-xs text-slate-600 leading-relaxed">{ui.profile.privacyDesc}</p>
            <label className="flex items-start gap-2.5 pt-1 cursor-pointer">
              <input
                type="checkbox"
                checked={consentGiven}
                onChange={(e) => setConsentGiven(e.target.checked)}
                className="mt-0.5 w-4 h-4 rounded border-slate-300 text-teal-600 focus:ring-teal-500"
              />
              <span className="text-xs font-medium text-slate-800">{ui.profile.consentLabel}</span>
            </label>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">
                {ui.profile.name} <span className="text-slate-400">{ui.profile.optional}</span>
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder={ui.profile.namePlaceholder}
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
              />
            </div>

            <div>
              <label className="block text-xs font-medium text-slate-600 mb-1">{ui.profile.age}</label>
              <input
                type="number"
                min="0"
                max="120"
                value={age}
                onChange={(e) => setAge(e.target.value)}
                placeholder={ui.profile.agePlaceholder}
                className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
              />
            </div>
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {ui.profile.gender} <span className="text-slate-400">{ui.profile.optional}</span>
            </label>
            <select
              value={gender}
              onChange={(e) => setGender(e.target.value)}
              className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm bg-white focus:outline-none focus:border-sky-400"
            >
              {ui.profile.genderOptions.map((g) => (
                <option key={g.value} value={g.value}>
                  {g.label}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {ui.profile.conditions}{' '}
              <span className="text-slate-400">{ui.profile.commaSeparated}</span>
            </label>
            <input
              type="text"
              value={conditionsText}
              onChange={(e) => setConditionsText(e.target.value)}
              placeholder={ui.profile.conditionsPlaceholder}
              className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {ui.profile.allergies}{' '}
              <span className="text-slate-400">{ui.profile.commaSeparated}</span>
            </label>
            <input
              type="text"
              value={allergiesText}
              onChange={(e) => setAllergiesText(e.target.value)}
              placeholder={ui.profile.allergiesPlaceholder}
              className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {ui.profile.medications}{' '}
              <span className="text-slate-400">{ui.profile.commaSeparated}</span>
            </label>
            <input
              type="text"
              value={medicationsText}
              onChange={(e) => setMedicationsText(e.target.value)}
              placeholder={ui.profile.medicationsPlaceholder}
              className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
            />
          </div>

          <div>
            <label className="block text-xs font-medium text-slate-600 mb-1">
              {ui.profile.history}
            </label>
            <textarea
              rows={3}
              value={medicalHistory}
              onChange={(e) => setMedicalHistory(e.target.value)}
              placeholder={ui.profile.historyPlaceholder}
              className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:outline-none focus:border-sky-400"
            />
          </div>

          {error && (
            <div className="rounded-xl bg-red-50 border border-red-200 px-3.5 py-2.5 text-xs text-red-700">
              {error}
            </div>
          )}
          {statusMsg && (
            <div className="rounded-xl bg-emerald-50 border border-emerald-200 px-3.5 py-2.5 text-xs text-emerald-800 flex items-center gap-1.5">
              <Check className="w-4 h-4" />
              {statusMsg}
            </div>
          )}

          <div className="flex items-center justify-between gap-2 pt-2">
            <button
              type="button"
              onClick={handleClear}
              className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl text-xs font-medium text-red-600 hover:bg-red-50 transition-colors"
            >
              <Trash2 className="w-3.5 h-3.5" />
              {ui.profile.deleteBtn}
            </button>

            <button
              type="submit"
              disabled={saving}
              className="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs sm:text-sm font-semibold shadow-2xs transition-colors disabled:opacity-60"
            >
              <Save className="w-4 h-4" />
              {saving ? ui.profile.savingBtn : ui.profile.saveBtn}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
