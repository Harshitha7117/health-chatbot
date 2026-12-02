import React, { useState, useRef, useEffect, useCallback } from 'react'
import { Mic, MicOff, Square } from 'lucide-react'
import { getLanguageMeta, getUiText } from '../utils/i18n'
import {
  appendTranscriptToInput,
  isSpeechRecognitionSupported,
  mergeSpeechChunks,
} from '../utils/speech'

export default function VoiceInput({
  language = 'en',
  currentValue = '',
  onTranscript,
  onInterimChange,
  onVoiceError,
  onRecordingChange,
  disabled = false,
}) {
  const [isRecording, setIsRecording] = useState(false)
  const [supported, setSupported] = useState(() => isSpeechRecognitionSupported())
  const [errorMsg, setErrorMsg] = useState('')

  const recognitionRef = useRef(null)
  const baseTextRef = useRef('')
  const finalByIndexRef = useRef(new Map())
  const interimRef = useRef('')
  const lastEmittedRef = useRef('')
  const committedOnEndRef = useRef(false)
  const errorTimerRef = useRef(null)

  const ui = getUiText(language)

  const reportError = useCallback(
    (msg) => {
      setErrorMsg(msg)
      onVoiceError?.(msg)
      if (errorTimerRef.current) clearTimeout(errorTimerRef.current)
      if (msg) {
        errorTimerRef.current = setTimeout(() => {
          setErrorMsg('')
        }, 6000)
      }
    },
    [onVoiceError]
  )

  const commitFinalIfChanged = useCallback(
    (finalText) => {
      const cleanFinal = (finalText || '').trim()
      if (!cleanFinal) return
      const composed = appendTranscriptToInput(baseTextRef.current, cleanFinal)
      if (composed !== lastEmittedRef.current) {
        lastEmittedRef.current = composed
        onTranscript?.(composed)
      }
    },
    [onTranscript]
  )

  const stopRecording = useCallback(() => {
    if (recognitionRef.current) {
      try {
        recognitionRef.current.stop()
      } catch {
        // ignore stop errors when already stopped
      }
    }
    setIsRecording(false)
    onRecordingChange?.(false)
  }, [onRecordingChange])

  // Check browser support & clean up active recognition on unmount
  useEffect(() => {
    setSupported(isSpeechRecognitionSupported())
    return () => {
      if (errorTimerRef.current) clearTimeout(errorTimerRef.current)
      if (recognitionRef.current) {
        try {
          recognitionRef.current.abort()
        } catch {
          // ignore
        }
        recognitionRef.current = null
      }
    }
  }, [])

  // Stop recording cleanly if language switches or input becomes disabled (e.g., message sent)
  useEffect(() => {
    if (isRecording) {
      stopRecording()
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [language, disabled])

  const startRecording = async () => {
    reportError('')

    const SpeechRecognition =
      typeof window !== 'undefined' &&
      (window.SpeechRecognition || window.webkitSpeechRecognition)
    if (!SpeechRecognition) {
      setSupported(false)
      reportError(ui.voice.unsupported)
      return
    }

    // Check microphone permission proactively when the Permissions API supports it
    try {
      if (navigator?.permissions?.query) {
        const perm = await navigator.permissions.query({ name: 'microphone' })
        if (perm?.state === 'denied') {
          reportError(ui.voice.permissionDenied)
          return
        }
      }
    } catch {
      // Some browsers (e.g. Firefox/Safari) do not support querying 'microphone' permission
    }

    try {
      // Snapshot existing typed text so we append cleanly instead of overwriting
      baseTextRef.current = currentValue || ''
      finalByIndexRef.current = new Map()
      interimRef.current = ''
      lastEmittedRef.current = currentValue || ''
      committedOnEndRef.current = false
      onInterimChange?.('')

      const recognition = new SpeechRecognition()
      const langMeta = getLanguageMeta(language)
      recognition.lang = langMeta.speechLang
      recognition.continuous = true
      recognition.interimResults = true
      recognition.maxAlternatives = 1

      recognition.onstart = () => {
        setIsRecording(true)
        onRecordingChange?.(true)
      }

      recognition.onresult = (event) => {
        const interimParts = []
        for (let i = event.resultIndex; i < event.results.length; i++) {
          const result = event.results[i]
          const transcript = (result?.[0]?.transcript || '').trim()
          if (!transcript) continue
          if (result.isFinal) {
            // Store by result index to prevent duplicate insertion across repeated events
            finalByIndexRef.current.set(i, transcript)
          } else {
            interimParts.push(transcript)
          }
        }

        const orderedFinals = Array.from(finalByIndexRef.current.entries())
          .sort((a, b) => a[0] - b[0])
          .map(([, val]) => val)
        const mergedFinal = mergeSpeechChunks(orderedFinals)
        const interimText = interimParts.join(' ').trim()

        interimRef.current = interimText
        onInterimChange?.(interimText)

        if (mergedFinal) {
          commitFinalIfChanged(mergedFinal)
        }
      }

      recognition.onerror = (event) => {
        const code = event?.error
        if (code === 'not-allowed' || code === 'service-not-allowed') {
          reportError(ui.voice.permissionDenied)
        } else if (code === 'audio-capture') {
          reportError(ui.voice.noMicFound)
        } else if (code === 'network') {
          reportError(ui.voice.networkError)
        } else if (code === 'no-speech') {
          reportError(ui.voice.noSpeech)
        } else if (code === 'language-not-supported') {
          reportError(ui.voice.languageUnsupported)
        } else if (code !== 'aborted') {
          reportError(ui.voice.captureError)
        }
        setIsRecording(false)
        onRecordingChange?.(false)
        onInterimChange?.('')
      }

      recognition.onend = () => {
        // Commit any trailing interim text once if the browser ended before marking it final
        if (!committedOnEndRef.current) {
          committedOnEndRef.current = true
          const orderedFinals = Array.from(finalByIndexRef.current.entries())
            .sort((a, b) => a[0] - b[0])
            .map(([, val]) => val)
          if (interimRef.current) {
            orderedFinals.push(interimRef.current)
          }
          const finalCombined = mergeSpeechChunks(orderedFinals)
          if (finalCombined) {
            commitFinalIfChanged(finalCombined)
          }
        }
        interimRef.current = ''
        onInterimChange?.('')
        setIsRecording(false)
        onRecordingChange?.(false)
        recognitionRef.current = null
      }

      recognitionRef.current = recognition
      recognition.start()
    } catch {
      setIsRecording(false)
      onRecordingChange?.(false)
      onInterimChange?.('')
      reportError(ui.voice.startError)
    }
  }

  const toggleRecording = () => {
    if (isRecording) {
      stopRecording()
    } else {
      startRecording()
    }
  }

  return (
    <div className="relative flex items-center">
      <button
        type="button"
        disabled={disabled}
        onClick={toggleRecording}
        title={
          !supported
            ? ui.voice.unsupported
            : isRecording
              ? ui.voice.stopTitle
              : ui.voice.speakTitle
        }
        aria-label={isRecording ? ui.voice.stopTitle : ui.voice.speakTitle}
        aria-pressed={isRecording}
        className={`relative p-2 rounded-xl transition-all ${
          isRecording
            ? 'bg-red-500 text-white shadow-sm'
            : !supported
              ? 'text-slate-400 hover:bg-slate-100'
              : 'text-slate-500 hover:text-sky-700 hover:bg-sky-50'
        } disabled:opacity-40 disabled:cursor-not-allowed`}
      >
        {isRecording && (
          <span className="absolute inset-0 rounded-xl bg-red-400 animate-pulse-ring pointer-events-none" />
        )}
        {!supported ? (
          <MicOff className="w-4 h-4 relative z-10" />
        ) : isRecording ? (
          <Square className="w-4 h-4 relative z-10 fill-current" />
        ) : (
          <Mic className="w-4 h-4 relative z-10" />
        )}
      </button>

      {isRecording && (
        <span className="hidden sm:inline-flex items-center gap-1 ml-1.5 px-2 py-0.5 rounded-full bg-red-50 text-red-600 text-[11px] font-medium border border-red-200">
          <span className="w-1.5 h-1.5 rounded-full bg-red-500 animate-pulse" />
          {ui.voice.listening}
        </span>
      )}

      {/* Compact fallback tooltip when parent does not display voice errors */}
      {errorMsg && !onVoiceError && (
        <div className="absolute bottom-full mb-2 right-0 max-w-xs bg-slate-800 text-white text-[11px] px-2.5 py-1.5 rounded-lg shadow-md z-30">
          {errorMsg}
        </div>
      )}
    </div>
  )
}
