import React, { useState } from 'react'
import { X, Settings, Volume2, Server, Trash2, CheckCircle2, AlertTriangle } from 'lucide-react'
import { getApiBaseUrl, setApiBaseUrl } from '../services/api'
import LanguageSelector from './LanguageSelector'
import { getUiText } from '../utils/i18n'
import {
  getAvailableSpeechVoices,
  isSpeechSynthesisSupported,
  selectVoiceForLanguage,
} from '../utils/speech'

export default function SettingsModal({
  isOpen,
  onClose,
  language = 'en',
  onLanguageChange,
  autoSpeak,
  onToggleAutoSpeak,
  availableVoices = [],
  onClearAllChats,
  onBackendUrlUpdated,
}) {
  const ui = getUiText(language)
  const [apiUrl, setApiUrl] = useState(getApiBaseUrl())
  const [savedNotice, setSavedNotice] = useState('')

  if (!isOpen) return null

  const ttsSupported = isSpeechSynthesisSupported()
  const liveVoices = availableVoices.length > 0 ? availableVoices : getAvailableSpeechVoices()
  const voiceInfo = selectVoiceForLanguage(liveVoices, language)
  const unavailableWarning = !ttsSupported
    ? ui.voice.ttsUnsupported
    : voiceInfo.requiresNativeVoice && !voiceInfo.available
      ? language === 'kn'
        ? ui.voice.voiceUnavailableKn
        : ui.voice.voiceUnavailableHi
      : null

  const handleSaveApi = (e) => {
    e.preventDefault()
    setApiBaseUrl(apiUrl)
    setSavedNotice(ui.settings.savedNotice)
    if (onBackendUrlUpdated) onBackendUrlUpdated()
    setTimeout(() => setSavedNotice(''), 2500)
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div className="fixed inset-0 bg-slate-900/30 backdrop-blur-[1px]" onClick={onClose} />
      <div className="relative z-10 w-full max-w-md rounded-2xl bg-white shadow-2xl border border-slate-200 overflow-hidden animate-fade-slide-up">
        <div className="flex items-center justify-between border-b border-slate-100 px-5 py-4">
          <div className="flex items-center gap-2">
            <Settings className="h-4 w-4 text-sky-600" />
            <h2 className="text-base font-semibold text-slate-900">{ui.settings.title}</h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="flex h-8 w-8 items-center justify-center rounded-lg text-slate-400 hover:bg-slate-100 hover:text-slate-600"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        <div className="p-5 space-y-5 text-sm">
          {/* Language */}
          <div className="space-y-1.5">
            <label className="block text-xs font-semibold text-slate-700">{ui.sidebar.language}</label>
            <LanguageSelector language={language} onChange={onLanguageChange} />
          </div>

          {/* Voice Auto-Read */}
          <div className="space-y-2">
            <div className="flex items-center justify-between gap-3 rounded-xl border border-slate-200/80 bg-slate-50/60 p-3">
              <div className="flex items-start gap-2.5">
                <Volume2 className="h-4 w-4 text-teal-600 mt-0.5 shrink-0" />
                <div>
                  <p className="text-xs font-semibold text-slate-800">{ui.settings.autoReadTitle}</p>
                  <p className="text-[11px] text-slate-500">
                    {ui.settings.autoReadDesc}
                  </p>
                </div>
              </div>
              <button
                type="button"
                role="switch"
                aria-checked={autoSpeak}
                onClick={() => onToggleAutoSpeak(!autoSpeak)}
                className={`relative inline-flex h-6 w-11 shrink-0 rounded-full transition ${
                  autoSpeak ? 'bg-teal-600' : 'bg-slate-300'
                }`}
              >
                <span
                  className={`inline-block h-5 w-5 transform rounded-full bg-white shadow transition mt-0.5 ${
                    autoSpeak ? 'translate-x-5' : 'translate-x-0.5'
                  }`}
                />
              </button>
            </div>

            {unavailableWarning ? (
              <div className="flex items-start gap-1.5 rounded-xl border border-amber-200 bg-amber-50/80 px-3 py-2 text-[11px] text-amber-900">
                <AlertTriangle className="h-3.5 w-3.5 shrink-0 text-amber-600 mt-0.5" />
                <span>{unavailableWarning}</span>
              </div>
            ) : voiceInfo.voice ? (
              <p className="px-1 text-[11px] text-slate-500">
                {ui.voice.voiceAvailablePrefix} <span className="font-medium text-slate-700">{voiceInfo.voice.name}</span> ({voiceInfo.voice.lang})
              </p>
            ) : null}
          </div>

          {/* FastAPI Backend URL */}
          <form onSubmit={handleSaveApi} className="space-y-1.5">
            <label className="flex items-center gap-1.5 text-xs font-semibold text-slate-700">
              <Server className="h-3.5 w-3.5 text-sky-600" />
              {ui.settings.backendUrl}
            </label>
            <div className="flex gap-2">
              <input
                type="url"
                value={apiUrl}
                onChange={(e) => setApiUrl(e.target.value)}
                placeholder="http://localhost:8000"
                className="flex-1 rounded-xl border border-slate-200 px-3 py-2 text-xs text-slate-700 focus:border-sky-400 focus:outline-none"
              />
              <button
                type="submit"
                className="rounded-xl bg-sky-600 px-3.5 py-2 text-xs font-medium text-white hover:bg-sky-700 transition"
              >
                {ui.settings.save}
              </button>
            </div>
            {savedNotice && (
              <p className="flex items-center gap-1 text-[11px] text-emerald-700">
                <CheckCircle2 className="h-3.5 w-3.5" />
                {savedNotice}
              </p>
            )}
          </form>

          {/* Clear Conversations */}
          <div className="border-t border-slate-100 pt-4 flex items-center justify-between gap-3">
            <div>
              <p className="text-xs font-semibold text-slate-800">{ui.settings.clearChatsTitle}</p>
              <p className="text-[11px] text-slate-500">{ui.settings.clearChatsDesc}</p>
            </div>
            <button
              type="button"
              onClick={() => {
                onClearAllChats()
                onClose()
              }}
              className="inline-flex items-center gap-1.5 rounded-xl border border-rose-200 bg-rose-50 px-3 py-1.5 text-xs font-medium text-rose-700 hover:bg-rose-100 transition"
            >
              <Trash2 className="h-3.5 w-3.5" />
              {ui.settings.clearBtn}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
