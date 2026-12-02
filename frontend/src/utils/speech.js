/**
 * Web Speech API utility for AI HealthMate (Feature 8: Voice-Based Interaction).
 *
 * Responsibilities:
 * - Build concise, natural spoken summaries from assistant responses (never raw JSON).
 * - Select an accurate browser SpeechSynthesisVoice for en, kn, hi, hinglish.
 * - Detect missing Kannada/Hindi voices honestly without false claims.
 * - Cleanly handle SpeechSynthesis cancellation and prevent overlapping speech sessions.
 */

import { getLanguageMeta } from './i18n.js'

const SPOKEN_CONNECTORS = {
  en: {
    emergencyPrefix: 'Emergency alert.',
    severityPrefix: 'Urgency level:',
    severityLevels: { Low: 'Low', Moderate: 'Moderate', High: 'High', Emergency: 'Emergency' },
    conditionsPrefix: 'Possible conditions to consider include',
    doctorPrefix: 'Doctor recommendation:',
    urgencyJoin: 'Recommended timing:',
    actionsPrefix: 'Immediate steps:',
  },
  kn: {
    emergencyPrefix: 'ತುರ್ತು ಎಚ್ಚರಿಕೆ.',
    severityPrefix: 'ತೀವ್ರತೆಯ ಮಟ್ಟ:',
    severityLevels: { Low: 'ಕಡಿಮೆ', Moderate: 'ಮಧ್ಯಮ', High: 'ಹೆಚ್ಚು', Emergency: 'ತುರ್ತು' },
    conditionsPrefix: 'ಪರಿಗಣಿಸಬಹುದಾದ ಸಂಭಾವ್ಯ ಸ್ಥಿತಿಗಳು:',
    doctorPrefix: 'ವೈದ್ಯರ ಸಲಹೆ:',
    urgencyJoin: 'ಸೂಚಿಸಲಾದ ಸಮಯ:',
    actionsPrefix: 'ತಕ್ಷಣದ ಕ್ರಮಗಳು:',
  },
  hi: {
    emergencyPrefix: 'आपातकालीन चेतावनी।',
    severityPrefix: 'गंभीरता स्तर:',
    severityLevels: { Low: 'कम', Moderate: 'मध्यम', High: 'अधिक', Emergency: 'आपातकाल' },
    conditionsPrefix: 'विचार करने योग्य संभावित स्थितियां हैं:',
    doctorPrefix: 'डॉक्टर परामर्श:',
    urgencyJoin: 'अनुशंसित समय:',
    actionsPrefix: 'तत्काल कदम:',
  },
  hinglish: {
    emergencyPrefix: 'Emergency alert.',
    severityPrefix: 'Severity level:',
    severityLevels: { Low: 'Low', Moderate: 'Moderate', High: 'High', Emergency: 'Emergency' },
    conditionsPrefix: 'Possible conditions jo consider ki ja sakti hain:',
    doctorPrefix: 'Doctor recommendation:',
    urgencyJoin: 'Recommended timing:',
    actionsPrefix: 'Turant steps:',
  },
}

/**
 * Strip markdown, emojis, bullet glyphs, and redundant whitespace for clean TTS playback.
 */
export function sanitizeForSpeech(text = '') {
  if (!text || typeof text !== 'string') return ''
  return text
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/`([^`]+)`/g, '$1')
    .replace(/\*\*([^*]+)\*\*/g, '$1')
    .replace(/\*([^*]+)\*/g, '$1')
    .replace(/#{1,6}\s*/g, '')
    .replace(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/gu, ' ')
    .replace(/[•▪►⚠️]/g, ' ')
    .replace(/^\s*[-*]\s+/gm, '')
    .replace(/\n{2,}/g, '. ')
    .replace(/\n/g, '. ')
    .replace(/\s+/g, ' ')
    .replace(/\.{2,}/g, '.')
    .replace(/\.\s*\./g, '.')
    .trim()
}

function truncateSentences(text, maxChars = 420) {
  if (!text || text.length <= maxChars) return text
  const slice = text.slice(0, maxChars)
  const lastStop = Math.max(
    slice.lastIndexOf('. '),
    slice.lastIndexOf('। '),
    slice.lastIndexOf('! '),
    slice.lastIndexOf('? ')
  )
  if (lastStop > maxChars * 0.45) {
    return slice.slice(0, lastStop + 1).trim()
  }
  return slice.trim()
}

function ensureSentenceEnd(str) {
  if (!str) return ''
  const trimmed = str.trim()
  if (/[.!?।]$/.test(trimmed)) return trimmed
  return `${trimmed}.`
}

/**
 * Build a concise, natural spoken summary from an assistant ChatMessage object.
 * Covers:
 * - Emergency guidance (highest priority)
 * - Normal conversational response
 * - Severity explanation
 * - Possible-condition summary (top 3 names)
 * - Doctor recommendation (specialty + urgency + reason)
 * Never reads raw JSON payloads.
 */
export function buildSpokenSummary(message, language = 'en') {
  if (!message) return ''
  const lang = SPOKEN_CONNECTORS[language] ? language : 'en'
  const c = SPOKEN_CONNECTORS[lang]
  const payload = message.payload || {}
  const parts = []

  const isEmergency = Boolean(payload.is_emergency || payload.severity_assessment?.level === 'Emergency')

  // 1. Emergency guidance takes highest priority
  if (isEmergency) {
    const cleanReply = truncateSentences(sanitizeForSpeech(message.content || ''), 380)
    if (cleanReply) {
      parts.push(ensureSentenceEnd(cleanReply))
    } else {
      parts.push(c.emergencyPrefix)
    }

    const sev = payload.severity_assessment
    if (sev?.explanation && !cleanReply.toLowerCase().includes(sev.explanation.slice(0, 25).toLowerCase())) {
      parts.push(ensureSentenceEnd(sanitizeForSpeech(sev.explanation)))
    }
    if (Array.isArray(sev?.immediate_actions) && sev.immediate_actions.length > 0) {
      const topActions = sev.immediate_actions.slice(0, 2).map((a) => sanitizeForSpeech(a)).join('. ')
      parts.push(ensureSentenceEnd(`${c.actionsPrefix} ${topActions}`))
    }
    if (payload.doctor_recommendation?.specialty) {
      parts.push(
        ensureSentenceEnd(
          `${c.doctorPrefix} ${sanitizeForSpeech(payload.doctor_recommendation.specialty)}`
        )
      )
    }
    return parts.join(' ').trim()
  }

  // 2. Medical report response: read plain-language explanation or summary (never raw lab JSON)
  if (payload.report_analysis) {
    const reportText = payload.report_analysis.ai_explanation || payload.report_analysis.extracted_summary || message.content
    const cleanReport = truncateSentences(sanitizeForSpeech(reportText), 480)
    if (cleanReport) parts.push(ensureSentenceEnd(cleanReport))
    return parts.join(' ').trim()
  }

  // 3. Normal conversational response (concise)
  const mainReply = truncateSentences(sanitizeForSpeech(message.content || ''), 360)
  if (mainReply) {
    parts.push(ensureSentenceEnd(mainReply))
  }

  // 4. Severity explanation
  const sev = payload.severity_assessment
  if (sev) {
    const levelLabel = c.severityLevels[sev.level] || sev.level
    const sevText = sev.explanation ? sanitizeForSpeech(sev.explanation) : ''
    parts.push(
      ensureSentenceEnd(
        `${c.severityPrefix} ${levelLabel}${sevText ? `. ${truncateSentences(sevText, 180)}` : ''}`
      )
    )
  }

  // 5. Possible-condition summary (top 3 names only — concise, never raw JSON)
  if (Array.isArray(payload.possible_conditions) && payload.possible_conditions.length > 0) {
    const topNames = payload.possible_conditions
      .slice(0, 3)
      .map((cond) => sanitizeForSpeech(cond.name))
      .filter(Boolean)
    if (topNames.length > 0) {
      parts.push(ensureSentenceEnd(`${c.conditionsPrefix} ${topNames.join(', ')}`))
    }
  }

  // 6. Doctor recommendation
  const doc = payload.doctor_recommendation
  if (doc && doc.specialty) {
    const spec = sanitizeForSpeech(doc.specialty)
    const urg = doc.urgency ? sanitizeForSpeech(doc.urgency) : ''
    const reason = doc.reason ? truncateSentences(sanitizeForSpeech(doc.reason), 150) : ''
    let docSentence = `${c.doctorPrefix} ${spec}`
    if (urg) docSentence += `. ${c.urgencyJoin} ${urg}`
    if (reason) docSentence += `. ${reason}`
    parts.push(ensureSentenceEnd(docSentence))
  }

  return parts.join(' ').trim()
}

/**
 * Append a speech transcript to existing typed input without overwriting or duplicating text.
 */
export function appendTranscriptToInput(baseText = '', transcript = '') {
  const cleanTranscript = (transcript || '').trim()
  if (!cleanTranscript) return baseText || ''

  const cleanBase = (baseText || '').trimEnd()
  if (!cleanBase) return cleanTranscript

  // Avoid duplicate insertion if the base already ends with the exact same transcript
  if (cleanBase.toLowerCase().endsWith(cleanTranscript.toLowerCase())) {
    return cleanBase
  }

  return `${cleanBase} ${cleanTranscript}`
}

/**
 * Deduplicate finalized speech chunks while keeping natural order.
 */
export function mergeSpeechChunks(chunks = []) {
  const merged = []
  for (const raw of chunks) {
    const text = (raw || '').trim()
    if (!text) continue
    if (merged.length > 0 && merged[merged.length - 1].toLowerCase() === text.toLowerCase()) {
      continue
    }
    merged.push(text)
  }
  return merged.join(' ').trim()
}

/**
 * Normalize BCP-47 voice language tags for reliable comparison (e.g. kn_IN -> kn-in).
 */
function normalizeTag(tag = '') {
  return String(tag).toLowerCase().replace(/_/g, '-').trim()
}

/**
 * Select the best matching SpeechSynthesisVoice for the chosen app language.
 *
 * Strictly honest for Kannada ('kn') and Hindi ('hi'):
 * - Never claims a Kannada or Hindi voice is available unless the browser actually provides one.
 * - For Hinglish ('hinglish'), prefers Indian English ('en-IN'), then Hindi ('hi-IN'), then any English voice.
 * - For English ('en'), prefers en-IN / en-US / en-GB, then any 'en' voice.
 */
export function selectVoiceForLanguage(voices = [], language = 'en') {
  const list = Array.isArray(voices) ? voices : []
  const langMeta = getLanguageMeta(language)
  const targetLang = langMeta.speechLang

  const findExact = (tag) => {
    const norm = normalizeTag(tag)
    return list.find((v) => normalizeTag(v.lang) === norm) || null
  }
  const findPrefix = (prefix) => {
    const norm = normalizeTag(prefix)
    return (
      list.find((v) => {
        const vLang = normalizeTag(v.lang)
        return vLang === norm || vLang.startsWith(`${norm}-`)
      }) || null
    )
  }

  if (language === 'kn') {
    const exact = findExact('kn-IN') || findPrefix('kn')
    return {
      voice: exact,
      available: Boolean(exact),
      targetLang: 'kn-IN',
      requiresNativeVoice: true,
    }
  }

  if (language === 'hi') {
    const exact = findExact('hi-IN') || findPrefix('hi')
    return {
      voice: exact,
      available: Boolean(exact),
      targetLang: 'hi-IN',
      requiresNativeVoice: true,
    }
  }

  if (language === 'hinglish') {
    const match =
      findExact('en-IN') ||
      findExact('hi-IN') ||
      findPrefix('en-IN') ||
      findExact('en-US') ||
      findPrefix('en')
    return {
      voice: match,
      available: Boolean(match),
      targetLang: match?.lang || 'en-IN',
      requiresNativeVoice: false,
    }
  }

  // English default
  const match =
    findExact('en-US') ||
    findExact('en-IN') ||
    findExact('en-GB') ||
    findPrefix('en')
  return {
    voice: match,
    available: Boolean(match),
    targetLang: match?.lang || targetLang,
    requiresNativeVoice: false,
  }
}

/**
 * Safely read browser SpeechSynthesis voices (returns [] if API unavailable).
 */
export function getAvailableSpeechVoices() {
  if (typeof window === 'undefined' || !window.speechSynthesis) return []
  try {
    return window.speechSynthesis.getVoices() || []
  } catch {
    return []
  }
}

export function isSpeechSynthesisSupported() {
  return (
    typeof window !== 'undefined' &&
    typeof window.speechSynthesis !== 'undefined' &&
    typeof window.SpeechSynthesisUtterance !== 'undefined'
  )
}

export function isSpeechRecognitionSupported() {
  return (
    typeof window !== 'undefined' &&
    Boolean(window.SpeechRecognition || window.webkitSpeechRecognition)
  )
}
