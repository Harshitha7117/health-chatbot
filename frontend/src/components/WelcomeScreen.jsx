import React from 'react'
import {
  Stethoscope,
  FileUp,
  Pill,
  BookOpen,
  HeartPulse,
  Sparkles,
} from 'lucide-react'
import { getUiText } from '../utils/i18n'

export default function WelcomeScreen({
  language = 'en',
  onSelectPrompt,
  onQuickAction,
}) {
  const ui = getUiText(language)

  const quickActions = [
    {
      id: 'symptoms',
      label: ui.quickActions.checkSymptoms,
      icon: Stethoscope,
      accent: 'text-sky-600 bg-sky-50 group-hover:bg-sky-100',
    },
    {
      id: 'report',
      label: ui.quickActions.uploadReport,
      icon: FileUp,
      accent: 'text-teal-600 bg-teal-50 group-hover:bg-teal-100',
    },
    {
      id: 'medicine',
      label: ui.quickActions.medicineInfo,
      icon: Pill,
      accent: 'text-emerald-600 bg-emerald-50 group-hover:bg-emerald-100',
    },
    {
      id: 'diseases',
      label: ui.quickActions.exploreDiseases,
      icon: BookOpen,
      accent: 'text-cyan-600 bg-cyan-50 group-hover:bg-cyan-100',
    },
  ]

  return (
    <div className="flex-1 flex flex-col items-center justify-center px-4 py-8 sm:py-12 max-w-2xl mx-auto w-full animate-fade-slide-up">
      {/* Minimal emblem */}
      <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-sky-500 to-teal-500 text-white flex items-center justify-center shadow-md shadow-sky-200/70 mb-5">
        <HeartPulse className="w-7 h-7" />
      </div>

      {/* Welcome Headline */}
      <h1 className="text-2xl sm:text-3xl font-bold text-slate-900 text-center tracking-tight">
        {ui.welcomeTitle}
      </h1>

      <p className="mt-3 text-sm sm:text-base text-slate-600 text-center leading-relaxed max-w-xl">
        {ui.welcomeDesc}
      </p>

      <p className="mt-2 text-xs sm:text-sm font-medium text-teal-700 text-center">
        {ui.welcomeSubtitle}
      </p>

      {/* Four Quick-Action Buttons */}
      <div className="mt-7 grid grid-cols-2 sm:grid-cols-4 gap-2.5 w-full">
        {quickActions.map((action) => {
          const Icon = action.icon
          return (
            <button
              key={action.id}
              type="button"
              onClick={() => onQuickAction(action.id)}
              className="group flex flex-col items-center justify-center gap-2 p-3.5 rounded-2xl bg-white border border-slate-200/80 hover:border-sky-300 hover:shadow-sm transition-all text-center"
            >
              <div
                className={`w-9 h-9 rounded-xl flex items-center justify-center transition-colors ${action.accent}`}
              >
                <Icon className="w-4 h-4" />
              </div>
              <span className="text-xs font-medium text-slate-700 group-hover:text-slate-900 leading-snug">
                {action.label}
              </span>
            </button>
          )
        })}
      </div>

      {/* Example Symptom Prompts */}
      <div className="mt-7 w-full">
        <div className="flex items-center justify-center gap-1.5 text-[11px] font-medium text-slate-400 uppercase tracking-wider mb-3">
          <Sparkles className="w-3.5 h-3.5 text-teal-500" />
          <span>{ui.tryExample}</span>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          {ui.examplePrompts.map((prompt) => (
            <button
              key={prompt}
              type="button"
              onClick={() => onSelectPrompt(prompt)}
              className="text-left px-4 py-2.5 rounded-xl bg-slate-50 hover:bg-sky-50/70 border border-slate-200/70 hover:border-sky-200 text-xs sm:text-sm text-slate-700 hover:text-sky-900 transition-colors"
            >
              &ldquo;{prompt}&rdquo;
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
