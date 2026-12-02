import React, { useState, useEffect, useCallback, useRef } from 'react'
import Sidebar from './components/Sidebar'
import ChatInterface from './components/ChatInterface'
import ReportUploader from './components/ReportUploader'
import HealthProfileModal from './components/HealthProfileModal'
import SymptomHistoryPanel from './components/SymptomHistoryPanel'
import MedicineInfoPanel from './components/MedicineInfoPanel'
import DiseaseInfoPanel from './components/DiseaseInfoPanel'
import SettingsModal from './components/SettingsModal'
import {
  checkBackendHealth,
  sendChatMessage,
  updateExtractedSymptoms,
  fetchSessions,
  fetchSessionDetail,
  updateSessionLanguageApi,
  deleteSession,
  clearAllSessions,
  fetchSymptomCatalog,
  fetchHealthProfile,
  formatApiError,
} from './services/api'
import { getUiText } from './utils/i18n'
import {
  buildSpokenSummary,
  getAvailableSpeechVoices,
  isSpeechSynthesisSupported,
  selectVoiceForLanguage,
} from './utils/speech'

const AUTO_SPEAK_STORAGE_KEY = 'healthmate_auto_speak'

export default function App() {
  // Layout & Panels (strictly single-page modals/drawers)
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false)
  const [mobileSidebarOpen, setMobileSidebarOpen] = useState(false)
  const [activePanel, setActivePanel] = useState(null) // 'profile' | 'history' | 'reports' | 'diseases' | 'medicines' | 'settings' | null
  const [diseaseInitialQuery, setDiseaseInitialQuery] = useState('')

  // Connection & Settings
  const [backendOnline, setBackendOnline] = useState(false)
  const [language, setLanguage] = useState(() => localStorage.getItem('healthmate_lang') || 'en')
  const [autoSpeak, setAutoSpeak] = useState(() => {
    try {
      return localStorage.getItem(AUTO_SPEAK_STORAGE_KEY) === 'true'
    } catch {
      return false
    }
  })

  // Chat & Clinical State
  const [sessions, setSessions] = useState([])
  const [activeSessionId, setActiveSessionId] = useState(null)
  const [messages, setMessages] = useState([])
  const [inputValue, setInputValue] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [errorMessage, setErrorMessage] = useState('')
  const [symptomCatalog, setSymptomCatalog] = useState([])
  const [healthProfile, setHealthProfile] = useState(null)

  // Text-to-Speech State
  const [speakingMessageId, setSpeakingMessageId] = useState(null)
  const [availableVoices, setAvailableVoices] = useState(() => getAvailableSpeechVoices())
  const [voiceWarning, setVoiceWarning] = useState('')
  const speechSessionRef = useRef(0)
  const autoSpeakRef = useRef(autoSpeak)

  useEffect(() => {
    autoSpeakRef.current = autoSpeak
    try {
      localStorage.setItem(AUTO_SPEAK_STORAGE_KEY, String(autoSpeak))
    } catch {
      // ignore storage quota errors
    }
  }, [autoSpeak])

  // Load browser SpeechSynthesis voices (handles async voiceschanged in Chromium/Edge)
  useEffect(() => {
    if (!isSpeechSynthesisSupported()) return
    const syncVoices = () => {
      setAvailableVoices(getAvailableSpeechVoices())
    }
    syncVoices()
    window.speechSynthesis.addEventListener?.('voiceschanged', syncVoices)
    window.speechSynthesis.onvoiceschanged = syncVoices
    return () => {
      window.speechSynthesis.removeEventListener?.('voiceschanged', syncVoices)
    }
  }, [])

  const refreshConnectionAndData = useCallback(async () => {
    try {
      await checkBackendHealth()
      setBackendOnline(true)
      const [sessionList, catalog, profile] = await Promise.all([
        fetchSessions().catch(() => []),
        fetchSymptomCatalog(language).catch(() => []),
        fetchHealthProfile().catch(() => null),
      ])
      setSessions(sessionList)
      setSymptomCatalog(catalog)
      setHealthProfile(profile)
    } catch {
      setBackendOnline(false)
    }
  }, [language])

  useEffect(() => {
    refreshConnectionAndData()
  }, [refreshConnectionAndData])

  useEffect(() => {
    localStorage.setItem('healthmate_lang', language)
  }, [language])

  const stopSpeaking = useCallback(() => {
    speechSessionRef.current += 1
    if (typeof window !== 'undefined' && window.speechSynthesis) {
      window.speechSynthesis.cancel()
    }
    setSpeakingMessageId(null)
  }, [])

  const handleLanguageChange = useCallback(
    async (newLang) => {
      stopSpeaking()
      setVoiceWarning('')
      setLanguage(newLang)
      localStorage.setItem('healthmate_lang', newLang)
      if (activeSessionId) {
        updateSessionLanguageApi(activeSessionId, newLang).catch(() => {})
      }
      const catalog = await fetchSymptomCatalog(newLang).catch(() => null)
      if (catalog) setSymptomCatalog(catalog)
    },
    [activeSessionId, stopSpeaking]
  )

  // Stop speech cleanly on unmount
  useEffect(() => {
    return () => {
      if (typeof window !== 'undefined' && window.speechSynthesis) {
        window.speechSynthesis.cancel()
      }
    }
  }, [])

  const getUnavailableVoiceNotice = useCallback((langCode) => {
    const ui = getUiText(langCode)
    if (langCode === 'kn') return ui.voice.voiceUnavailableKn
    if (langCode === 'hi') return ui.voice.voiceUnavailableHi
    return ui.voice.voiceUnavailableGeneric
  }, [])

  const speakMessage = useCallback(
    (msg, overrideLang = null) => {
      const targetLang = overrideLang || language
      const ui = getUiText(targetLang)

      if (!isSpeechSynthesisSupported()) {
        setSpeakingMessageId(null)
        setVoiceWarning(ui.voice.ttsUnsupported)
        return false
      }

      // Cancel any active speech session first to prevent overlapping audio
      speechSessionRef.current += 1
      const sessionToken = speechSessionRef.current
      window.speechSynthesis.cancel()

      const liveVoices = getAvailableSpeechVoices()
      const voices = liveVoices.length > 0 ? liveVoices : availableVoices
      const selection = selectVoiceForLanguage(voices, targetLang)

      // Honestly notify the user when Kannada or Hindi browser voice is unavailable
      if (selection.requiresNativeVoice && !selection.available) {
        setSpeakingMessageId(null)
        setVoiceWarning(getUnavailableVoiceNotice(targetLang))
        return false
      }

      // If no voices at all are available for English/Hinglish either, notify gently
      if (voices.length > 0 && !selection.available) {
        setSpeakingMessageId(null)
        setVoiceWarning(getUnavailableVoiceNotice(targetLang))
        return false
      }

      const spokenText = buildSpokenSummary(msg, targetLang)
      if (!spokenText) {
        setSpeakingMessageId(null)
        return false
      }

      setVoiceWarning('')
      const utterance = new SpeechSynthesisUtterance(spokenText)
      utterance.lang = selection.targetLang
      if (selection.voice) {
        utterance.voice = selection.voice
      }
      utterance.rate = 0.98
      utterance.onend = () => {
        if (speechSessionRef.current === sessionToken) {
          setSpeakingMessageId(null)
        }
      }
      utterance.onerror = () => {
        if (speechSessionRef.current === sessionToken) {
          setSpeakingMessageId(null)
        }
      }

      setSpeakingMessageId(msg.id)
      window.speechSynthesis.speak(utterance)
      return true
    },
    [language, availableVoices, getUnavailableVoiceNotice]
  )

  const handleToggleAutoSpeak = useCallback(
    (nextValue) => {
      const enabled = Boolean(nextValue)
      setAutoSpeak(enabled)
      if (!enabled) {
        stopSpeaking()
        setVoiceWarning('')
        return
      }
      if (!isSpeechSynthesisSupported()) {
        setVoiceWarning(getUiText(language).voice.ttsUnsupported)
        return
      }
      const voices = getAvailableSpeechVoices()
      const selection = selectVoiceForLanguage(voices.length ? voices : availableVoices, language)
      if (selection.requiresNativeVoice && !selection.available) {
        setVoiceWarning(getUnavailableVoiceNotice(language))
      } else {
        setVoiceWarning('')
      }
    },
    [language, availableVoices, stopSpeaking, getUnavailableVoiceNotice]
  )

  const handleToggleSpeak = useCallback(
    (msg) => {
      if (speakingMessageId === msg.id) {
        stopSpeaking()
      } else {
        speakMessage(msg)
      }
    },
    [speakingMessageId, stopSpeaking, speakMessage]
  )

  const handleNewChat = () => {
    stopSpeaking()
    setActiveSessionId(null)
    setMessages([])
    setInputValue('')
    setErrorMessage('')
  }

  const handleSelectSession = async (sessionId) => {
    stopSpeaking()
    setErrorMessage('')
    try {
      const detail = await fetchSessionDetail(sessionId)
      setActiveSessionId(sessionId)
      // Preserve previous messages verbatim in their original stored language; sync session language cleanly
      setMessages(detail.messages || [])
      if (detail.language && detail.language !== language) {
        setLanguage(detail.language)
      }
    } catch (err) {
      setErrorMessage(formatApiError(err, language) || getUiText(language).errors.loadSession)
    }
  }

  const handleDeleteSession = async (sessionId) => {
    try {
      await deleteSession(sessionId)
      setSessions((prev) => prev.filter((s) => s.id !== sessionId))
      if (activeSessionId === sessionId) {
        handleNewChat()
      }
    } catch {
      setErrorMessage(getUiText(language).errors.deleteSession)
    }
  }

  const handleClearCurrentChat = async () => {
    if (activeSessionId) {
      await handleDeleteSession(activeSessionId)
    } else {
      handleNewChat()
    }
  }

  const handleClearAllChats = async () => {
    try {
      await clearAllSessions()
      setSessions([])
      handleNewChat()
    } catch {
      setErrorMessage(getUiText(language).errors.clearSessions)
    }
  }

  const sendText = async (textToSend, followUpMeta = null) => {
    const cleaned = (textToSend ?? inputValue).trim()
    if (!cleaned || isLoading) return false

    stopSpeaking()
    setErrorMessage('')
    setInputValue('')

    const optimisticUserMsg = {
      id: `local-${Date.now()}`,
      role: 'user',
      content: cleaned,
      timestamp: new Date().toISOString(),
    }
    setMessages((prev) => [...prev, optimisticUserMsg])
    setIsLoading(true)

    try {
      const response = await sendChatMessage({
        sessionId: activeSessionId,
        message: cleaned,
        language,
        profileContext: healthProfile,
        questionId: followUpMeta?.questionId,
        followUpField: followUpMeta?.field,
        followUpAnswer: followUpMeta?.answer,
      })

      setBackendOnline(true)
      setActiveSessionId(response.session_id)

      const aiMsg = {
        id: response.message_id,
        role: 'assistant',
        content: response.reply,
        timestamp: response.timestamp,
        payload: {
          is_emergency: response.is_emergency,
          extracted_symptoms: response.extracted_symptoms,
          duration: response.duration,
          reported_severity: response.reported_severity,
          follow_up_questions: response.follow_up_questions,
          possible_conditions: response.possible_conditions,
          symptom_relationships: response.symptom_relationships,
          severity_assessment: response.severity_assessment,
          doctor_recommendation: response.doctor_recommendation,
          medicine_info: response.medicine_info,
          disease_info: response.disease_info,
          profile_considerations: response.profile_considerations,
          disclaimer: response.disclaimer,
        },
      }

      setMessages((prev) => [...prev, aiMsg])

      if (autoSpeakRef.current) {
        speakMessage(aiMsg, language)
      }

      const updatedSessions = await fetchSessions().catch(() => null)
      if (updatedSessions) setSessions(updatedSessions)
      return true
    } catch (err) {
      setErrorMessage(formatApiError(err, language))
      return false
    } finally {
      setIsLoading(false)
    }
  }

  const handleSelectFollowUp = (selection) => {
    if (typeof selection === 'string') {
      sendText(selection)
      return
    }
    if (!selection?.answer) return
    sendText(selection.answer, {
      questionId: selection.questionId,
      field: selection.field,
      answer: selection.answer,
    })
  }

  const handleUpdateSymptoms = async ({ symptoms, duration, severityHint }) => {
    if (!activeSessionId || isLoading) return
    stopSpeaking()
    setErrorMessage('')
    setIsLoading(true)

    try {
      const response = await updateExtractedSymptoms({
        sessionId: activeSessionId,
        symptoms,
        duration,
        severityHint,
        language,
        profileContext: healthProfile,
      })

      const aiMsg = {
        id: response.message_id,
        role: 'assistant',
        content: response.reply,
        timestamp: response.timestamp,
        payload: {
          is_emergency: response.is_emergency,
          extracted_symptoms: response.extracted_symptoms,
          duration: response.duration,
          reported_severity: response.reported_severity,
          follow_up_questions: response.follow_up_questions,
          possible_conditions: response.possible_conditions,
          symptom_relationships: response.symptom_relationships,
          severity_assessment: response.severity_assessment,
          doctor_recommendation: response.doctor_recommendation,
          profile_considerations: response.profile_considerations,
          disclaimer: response.disclaimer,
        },
      }
      setMessages((prev) => [...prev, aiMsg])

      if (autoSpeakRef.current) {
        speakMessage(aiMsg, language)
      }

      const updatedSessions = await fetchSessions().catch(() => null)
      if (updatedSessions) setSessions(updatedSessions)
    } catch (err) {
      setErrorMessage(formatApiError(err, language) || getUiText(language).errors.recalcSymptoms)
    } finally {
      setIsLoading(false)
    }
  }

  const handleQuickAction = (actionId) => {
    if (actionId === 'symptoms') {
      setInputValue(getUiText(language).chat.checkSymptomPrefix)
    } else if (actionId === 'report') {
      setActivePanel('reports')
    } else if (actionId === 'medicine') {
      setActivePanel('medicines')
    } else if (actionId === 'diseases') {
      setDiseaseInitialQuery('')
      setActivePanel('diseases')
    }
  }

  const handleReportAnalyzed = async (analysis) => {
    if (analysis?.session_id && analysis.session_id !== activeSessionId) {
      setActiveSessionId(analysis.session_id)
    }

    const userMsg = {
      id: `rep-user-${Date.now()}`,
      role: 'user',
      content: `${getUiText(language).report.uploadedPrefix} ${analysis.filename}`,
      timestamp: new Date().toISOString(),
    }
    const aiMsg = {
      id: `rep-ai-${Date.now() + 1}`,
      role: 'assistant',
      content: analysis.extracted_summary,
      timestamp: analysis.created_at || new Date().toISOString(),
      payload: {
        report_analysis: analysis,
        disclaimer: analysis.disclaimer,
      },
    }
    setMessages((prev) => [...prev, userMsg, aiMsg])

    if (autoSpeakRef.current) {
      speakMessage(aiMsg, language)
    }

    const updatedSessions = await fetchSessions().catch(() => null)
    if (updatedSessions) setSessions(updatedSessions)
  }

  const handleExploreDisease = (query) => {
    setDiseaseInitialQuery(query || '')
    setActivePanel('diseases')
  }

  return (
    <div className="flex h-screen w-screen overflow-hidden bg-slate-50">
      {/* Compact Collapsible Left Sidebar */}
      <Sidebar
        collapsed={sidebarCollapsed}
        onToggleCollapse={() => setSidebarCollapsed((c) => !c)}
        mobileOpen={mobileSidebarOpen}
        onCloseMobile={() => setMobileSidebarOpen(false)}
        sessions={sessions}
        activeSessionId={activeSessionId}
        onNewChat={handleNewChat}
        onSelectSession={handleSelectSession}
        onDeleteSession={handleDeleteSession}
        onOpenPanel={(panel) => {
          if (panel === 'diseases') setDiseaseInitialQuery('')
          setActivePanel(panel)
        }}
        language={language}
        onLanguageChange={handleLanguageChange}
        hasProfile={Boolean(healthProfile?.consent_given)}
      />

      {/* Primary Main Chat Area (~75–85% width) */}
      <ChatInterface
        sidebarCollapsed={sidebarCollapsed}
        onExpandSidebar={() => setSidebarCollapsed(false)}
        onOpenMobileSidebar={() => setMobileSidebarOpen(true)}
        backendOnline={backendOnline}
        language={language}
        onLanguageChange={handleLanguageChange}
        hasProfile={Boolean(healthProfile?.consent_given)}
        onOpenProfile={() => setActivePanel('profile')}
        messages={messages}
        isLoading={isLoading}
        errorMessage={errorMessage}
        onDismissError={() => setErrorMessage('')}
        voiceWarning={voiceWarning}
        onDismissVoiceWarning={() => setVoiceWarning('')}
        inputValue={inputValue}
        onInputChange={setInputValue}
        onSendMessage={() => sendText()}
        onClearCurrentChat={handleClearCurrentChat}
        onQuickAction={handleQuickAction}
        onOpenReportUploader={() => setActivePanel('reports')}
        symptomCatalog={symptomCatalog}
        onSelectFollowUp={handleSelectFollowUp}
        onUpdateSymptoms={handleUpdateSymptoms}
        onExploreDisease={handleExploreDisease}
        speakingMessageId={speakingMessageId}
        onToggleSpeak={handleToggleSpeak}
        onStopSpeaking={stopSpeaking}
        autoSpeak={autoSpeak}
        onToggleAutoSpeak={handleToggleAutoSpeak}
      />

      {/* Contextual Modals & Drawers (All 13 features on ONE SINGLE PAGE) */}
      <ReportUploader
        isOpen={activePanel === 'reports'}
        onClose={() => setActivePanel(null)}
        sessionId={activeSessionId}
        language={language}
        onReportAnalyzed={handleReportAnalyzed}
      />

      <HealthProfileModal
        isOpen={activePanel === 'profile'}
        onClose={() => setActivePanel(null)}
        profile={healthProfile}
        language={language}
        onProfileSaved={(saved) => setHealthProfile(saved)}
      />

      <SymptomHistoryPanel
        isOpen={activePanel === 'history'}
        onClose={() => setActivePanel(null)}
        onOpenSession={handleSelectSession}
        language={language}
      />

      <MedicineInfoPanel
        isOpen={activePanel === 'medicines'}
        onClose={() => setActivePanel(null)}
        onAskInChat={(prompt) => sendText(prompt)}
        language={language}
      />

      <DiseaseInfoPanel
        isOpen={activePanel === 'diseases'}
        onClose={() => setActivePanel(null)}
        initialQuery={diseaseInitialQuery}
        language={language}
        onAskInChat={(prompt) => sendText(prompt)}
      />

      <SettingsModal
        isOpen={activePanel === 'settings'}
        onClose={() => setActivePanel(null)}
        language={language}
        onLanguageChange={handleLanguageChange}
        autoSpeak={autoSpeak}
        onToggleAutoSpeak={handleToggleAutoSpeak}
        availableVoices={availableVoices}
        onClearAllChats={handleClearAllChats}
        onBackendUrlUpdated={refreshConnectionAndData}
      />
    </div>
  )
}
