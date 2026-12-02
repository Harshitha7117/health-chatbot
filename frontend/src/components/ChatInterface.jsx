import React, { useRef, useEffect } from 'react'
import {
  HeartPulse,
  PanelLeftOpen,
  Menu,
  UserCircle2,
  Trash2,
  AlertCircle,
  AlertTriangle,
} from 'lucide-react'
import WelcomeScreen from './WelcomeScreen'
import ChatMessage from './ChatMessage'
import ChatInput from './ChatInput'
import LanguageSelector from './LanguageSelector'
import { getUiText } from '../utils/i18n'

export default function ChatInterface({
  sidebarCollapsed,
  onExpandSidebar,
  onOpenMobileSidebar,
  backendOnline,
  language,
  onLanguageChange,
  hasProfile,
  onOpenProfile,
  messages = [],
  isLoading = false,
  errorMessage = '',
  onDismissError,
  voiceWarning = '',
  onDismissVoiceWarning,
  inputValue,
  onInputChange,
  onSendMessage,
  onClearCurrentChat,
  onQuickAction,
  onOpenReportUploader,
  symptomCatalog = [],
  onSelectFollowUp,
  onUpdateSymptoms,
  onExploreDisease,
  speakingMessageId,
  onToggleSpeak,
  onStopSpeaking,
  autoSpeak = false,
  onToggleAutoSpeak,
}) {
  const bottomRef = useRef(null)
  const ui = getUiText(language)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, isLoading])

  return (
    <main className="flex-1 flex flex-col min-w-0 h-full bg-white">
      {/* Compact Top Header */}
      <header className="shrink-0 h-14 px-3 sm:px-5 border-b border-slate-100 bg-white/90 backdrop-blur-sm flex items-center justify-between gap-2 z-20">
        <div className="flex items-center gap-2.5 min-w-0">
          {/* Mobile menu button */}
          <button
            type="button"
            onClick={onOpenMobileSidebar}
            className="lg:hidden p-2 rounded-xl text-slate-500 hover:text-slate-800 hover:bg-slate-100"
            aria-label={ui.header.openMenu}
          >
            <Menu className="w-5 h-5" />
          </button>

          {/* Desktop expand button when sidebar collapsed */}
          {sidebarCollapsed && (
            <button
              type="button"
              onClick={onExpandSidebar}
              title={ui.header.openSidebar}
              className="hidden lg:flex p-2 rounded-xl text-slate-500 hover:text-slate-800 hover:bg-slate-100"
            >
              <PanelLeftOpen className="w-4 h-4" />
            </button>
          )}

          {/* Brand & Status */}
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-8 h-8 rounded-xl bg-gradient-to-br from-sky-500 to-teal-500 text-white flex items-center justify-center shrink-0">
              <HeartPulse className="w-4 h-4" />
            </div>
            <div className="min-w-0">
              <div className="flex items-center gap-2">
                <span className="text-sm font-bold text-slate-900 truncate">AI HealthMate</span>
              </div>
              <div className="flex items-center gap-1.5">
                <span
                  className={`w-1.5 h-1.5 rounded-full ${
                    backendOnline ? 'bg-emerald-500' : 'bg-amber-400 animate-pulse'
                  }`}
                />
                <span className="text-[11px] text-slate-500 truncate">
                  {backendOnline ? ui.online : ui.offline}
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Right Controls: Clear chat, Selected Language, Profile Icon */}
        <div className="flex items-center gap-2">
          {messages.length > 0 && (
            <button
              type="button"
              onClick={onClearCurrentChat}
              title={ui.header.clearTitle}
              className="hidden sm:inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-xs text-slate-500 hover:text-red-600 hover:bg-red-50 transition-colors"
            >
              <Trash2 className="w-3.5 h-3.5" />
              <span>{ui.header.clear}</span>
            </button>
          )}

          <LanguageSelector
            language={language}
            onChange={onLanguageChange}
            variant="compact"
          />

          <button
            type="button"
            onClick={onOpenProfile}
            title={ui.header.profileTitle}
            className="relative p-1.5 rounded-full text-slate-600 hover:text-sky-700 hover:bg-sky-50 transition-colors"
          >
            <UserCircle2 className="w-6 h-6" />
            {hasProfile && (
              <span className="absolute top-1 right-1 w-2 h-2 rounded-full bg-emerald-500 ring-2 ring-white" />
            )}
          </button>
        </div>
      </header>

      {/* Friendly Error Banner */}
      {errorMessage && (
        <div className="shrink-0 px-4 pt-3">
          <div className="max-w-3xl mx-auto flex items-center justify-between gap-2 rounded-xl bg-red-50 border border-red-200 px-3.5 py-2 text-xs text-red-700">
            <div className="flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{errorMessage}</span>
            </div>
            <button
              type="button"
              onClick={onDismissError}
              className="text-red-500 hover:text-red-800 font-medium"
            >
              {ui.chat.dismiss}
            </button>
          </div>
        </div>
      )}

      {/* Friendly Voice Warning Banner (non-blocking — text chat remains usable) */}
      {voiceWarning && (
        <div className="shrink-0 px-4 pt-2.5">
          <div className="max-w-3xl mx-auto flex items-center justify-between gap-2 rounded-xl bg-amber-50 border border-amber-200 px-3.5 py-2 text-xs text-amber-900 animate-fade-slide-up">
            <div className="flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 shrink-0 text-amber-600" />
              <span>{voiceWarning}</span>
            </div>
            <button
              type="button"
              onClick={onDismissVoiceWarning}
              className="text-amber-700 hover:text-amber-950 font-medium shrink-0"
            >
              {ui.chat.dismiss}
            </button>
          </div>
        </div>
      )}

      {/* Main Scrollable Chat Stream */}
      <div className="flex-1 overflow-y-auto flex flex-col">
        {messages.length === 0 ? (
          <WelcomeScreen
            language={language}
            onSelectPrompt={(prompt) => onInputChange(prompt)}
            onQuickAction={onQuickAction}
          />
        ) : (
          <div className="flex-1 max-w-3xl w-full mx-auto px-3 sm:px-6 py-6 space-y-5">
            {messages.map((msg, idx) => (
              <ChatMessage
                key={msg.id}
                message={msg}
                language={language}
                isLatest={idx === messages.length - 1}
                symptomCatalog={symptomCatalog}
                onSelectFollowUp={onSelectFollowUp}
                onUpdateSymptoms={onUpdateSymptoms}
                onExploreDisease={onExploreDisease}
                speakingMessageId={speakingMessageId}
                onToggleSpeak={onToggleSpeak}
                disabled={isLoading}
              />
            ))}

            {/* AI Typing Indicator */}
            {isLoading && (
              <div className="flex items-start gap-3 animate-fade-slide-up">
                <div className="w-8 h-8 rounded-full bg-gradient-to-br from-sky-500 to-teal-500 text-white flex items-center justify-center shrink-0">
                  <HeartPulse className="w-4 h-4" />
                </div>
                <div className="rounded-2xl rounded-tl-md bg-white border border-slate-200/80 px-4 py-3.5 shadow-2xs flex items-center gap-2">
                  <div className="flex items-center gap-1">
                    <span className="w-2 h-2 rounded-full bg-teal-500 animate-typing-dot typing-dot-1" />
                    <span className="w-2 h-2 rounded-full bg-teal-500 animate-typing-dot typing-dot-2" />
                    <span className="w-2 h-2 rounded-full bg-teal-500 animate-typing-dot typing-dot-3" />
                  </div>
                  <span className="text-xs text-slate-400 ml-1">
                    {ui.chat.analyzing}
                  </span>
                </div>
              </div>
            )}

            <div ref={bottomRef} />
          </div>
        )}
      </div>

      {/* Fixed Bottom Chat Input */}
      <ChatInput
        value={inputValue}
        onChange={onInputChange}
        onSend={onSendMessage}
        onOpenReportUploader={onOpenReportUploader}
        language={language}
        onLanguageChange={onLanguageChange}
        disabled={isLoading}
        isSpeaking={Boolean(speakingMessageId)}
        onStopSpeaking={onStopSpeaking}
        autoSpeak={autoSpeak}
        onToggleAutoSpeak={onToggleAutoSpeak}
      />
    </main>
  )
}
