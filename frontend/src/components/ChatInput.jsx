import React, { useEffect, useRef, useState } from 'react'
import { Send, Paperclip, VolumeX, Volume2, AlertTriangle, X } from 'lucide-react'
import VoiceInput from './VoiceInput'
import LanguageSelector from './LanguageSelector'
import { getUiText } from '../utils/i18n'

export default function ChatInput({
  value,
  onChange,
  onSend,
  onOpenReportUploader,
  language,
  onLanguageChange,
  disabled = false,
  isSpeaking = false,
  onStopSpeaking,
  autoSpeak = false,
  onToggleAutoSpeak,
  inputRef: externalRef,
}) {
  const internalRef = useRef(null)
  const textareaRef = externalRef || internalRef
  const [liveTranscript, setLiveTranscript] = useState('')
  const [voiceNotice, setVoiceNotice] = useState('')
  const t = getUiText(language)

  useEffect(() => {
    const el = textareaRef.current
    if (!el) return
    el.style.height = 'auto'
    el.style.height = Math.min(el.scrollHeight, 140) + 'px'
  }, [value, textareaRef])

  useEffect(() => {
    setVoiceNotice('')
    setLiveTranscript('')
  }, [language])

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      if (value.trim() && !disabled) {
        setLiveTranscript('')
        onSend(value)
      }
    }
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    if (value.trim() && !disabled) {
      setLiveTranscript('')
      onSend(value)
    }
  }

  return (
    <div className="shrink-0 border-t border-slate-200/80 bg-white/95 backdrop-blur-sm px-3 py-3 sm:px-6">
      <div className="mx-auto max-w-3xl">
        {/* Stop Speaking Pill */}
        {isSpeaking && onStopSpeaking && (
          <div className="mb-2 flex justify-center">
            <button
              type="button"
              onClick={onStopSpeaking}
              className="inline-flex items-center gap-1.5 rounded-full bg-red-50 border border-red-200 px-3 py-1 text-xs font-medium text-red-700 hover:bg-red-100 transition-colors animate-fade-slide-up"
            >
              <VolumeX className="h-3.5 w-3.5" />
              {t.input.stopSpeaking}
            </button>
          </div>
        )}

        {/* Live Transcription Preview */}
        {liveTranscript && (
          <div className="mb-2 flex items-center gap-2 rounded-xl border border-sky-200/80 bg-sky-50/70 px-3 py-1.5 text-xs text-sky-900 animate-fade-slide-up">
            <span className="h-2 w-2 shrink-0 rounded-full bg-red-500 animate-pulse" />
            <span className="font-medium text-sky-700 shrink-0">{t.voice.liveLabel}</span>
            <span className="italic text-slate-700 truncate">{liveTranscript}</span>
          </div>
        )}

        {/* Friendly Voice Input Warning (mic denied / unsupported browser) */}
        {voiceNotice && (
          <div className="mb-2 flex items-center justify-between gap-2 rounded-xl border border-amber-200 bg-amber-50/90 px-3 py-1.5 text-xs text-amber-900 animate-fade-slide-up">
            <div className="flex items-center gap-2 min-w-0">
              <AlertTriangle className="h-3.5 w-3.5 shrink-0 text-amber-600" />
              <span className="leading-snug">{voiceNotice}</span>
            </div>
            <button
              type="button"
              onClick={() => setVoiceNotice('')}
              aria-label={t.chat.dismiss}
              className="shrink-0 rounded-md p-0.5 text-amber-700 hover:bg-amber-100"
            >
              <X className="h-3.5 w-3.5" />
            </button>
          </div>
        )}

        <form
          onSubmit={handleSubmit}
          className="rounded-2xl border border-slate-200 bg-white shadow-sm transition focus-within:border-sky-400 focus-within:ring-4 focus-within:ring-sky-50"
        >
          <div className="flex items-end gap-1.5 px-2.5 py-2">
            {/* Medical Report Attachment Button */}
            <button
              type="button"
              onClick={onOpenReportUploader}
              disabled={disabled}
              title={t.input.attachTitle}
              aria-label={t.input.attachTitle}
              className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl text-slate-500 transition hover:bg-teal-50 hover:text-teal-600 disabled:opacity-40"
            >
              <Paperclip className="h-4 w-4" />
            </button>

            {/* Auto-expanding Textarea */}
            <textarea
              ref={textareaRef}
              rows={1}
              value={value}
              onChange={(e) => onChange(e.target.value)}
              onKeyDown={handleKeyDown}
              disabled={disabled}
              placeholder={t.placeholder}
              className="max-h-36 min-h-[36px] flex-1 resize-none bg-transparent py-2 text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none disabled:opacity-60"
            />

            {/* Voice Input Button (appends transcript cleanly without overwriting typed text) */}
            <VoiceInput
              language={language}
              currentValue={value}
              disabled={disabled}
              onTranscript={(composedText) => onChange(composedText)}
              onInterimChange={setLiveTranscript}
              onVoiceError={setVoiceNotice}
            />

            {/* Send Button */}
            <button
              type="submit"
              disabled={disabled || !value.trim()}
              aria-label={t.input.send}
              className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-sky-600 text-white shadow-sm transition hover:bg-sky-700 active:scale-95 disabled:bg-slate-200 disabled:text-slate-400 disabled:shadow-none disabled:cursor-not-allowed"
            >
              <Send className="h-4 w-4" />
            </button>
          </div>

          {/* Subtle bottom toolbar inside input */}
          <div className="flex items-center justify-between border-t border-slate-100 px-3 py-1.5 text-[11px] text-slate-400">
            <div className="flex items-center gap-2">
              <LanguageSelector
                language={language}
                onChange={onLanguageChange}
                variant="input"
              />
              {onToggleAutoSpeak && (
                <button
                  type="button"
                  role="switch"
                  aria-checked={autoSpeak}
                  onClick={() => onToggleAutoSpeak(!autoSpeak)}
                  title={autoSpeak ? t.voice.autoSpeakOn : t.voice.autoSpeakOff}
                  className={`inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11px] font-medium transition ${
                    autoSpeak
                      ? 'border-teal-200 bg-teal-50 text-teal-700'
                      : 'border-slate-200 bg-slate-50/70 text-slate-500 hover:bg-slate-100'
                  }`}
                >
                  {autoSpeak ? (
                    <Volume2 className="h-3 w-3 text-teal-600" />
                  ) : (
                    <VolumeX className="h-3 w-3 text-slate-400" />
                  )}
                  <span>{t.voice.autoSpeakLabel}</span>
                </button>
              )}
              <span className="hidden md:inline text-slate-400">
                {t.input.pressEnterHint}
              </span>
            </div>
            <span className="text-[10px] text-slate-400">
              {t.input.emergencyHint}
            </span>
          </div>
        </form>
      </div>
    </div>
  )
}
