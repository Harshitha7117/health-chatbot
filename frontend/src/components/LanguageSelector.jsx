import React, { useState, useRef, useEffect } from 'react'
import { Globe, Check, ChevronDown } from 'lucide-react'
import { LANGUAGES, getLanguageMeta, getUiText } from '../utils/i18n'

export default function LanguageSelector({
  language,
  onChange,
  variant = 'compact', // 'compact' | 'sidebar' | 'input'
}) {
  const [open, setOpen] = useState(false)
  const containerRef = useRef(null)
  const current = getLanguageMeta(language)
  const ui = getUiText(language)

  useEffect(() => {
    const handleOutside = (e) => {
      if (containerRef.current && !containerRef.current.contains(e.target)) {
        setOpen(false)
      }
    }
    document.addEventListener('mousedown', handleOutside)
    return () => document.removeEventListener('mousedown', handleOutside)
  }, [])

  const menuPosition =
    variant === 'input'
      ? 'bottom-full mb-2 right-0'
      : variant === 'sidebar'
      ? 'bottom-full mb-2 left-0 w-full'
      : 'top-full mt-1.5 right-0'

  return (
    <div ref={containerRef} className="relative">
      {variant === 'sidebar' ? (
        <button
          type="button"
          onClick={() => setOpen((o) => !o)}
          className="w-full flex items-center justify-between gap-2 px-3 py-2 rounded-xl text-sm text-slate-600 hover:bg-slate-100 hover:text-slate-900 transition-colors"
        >
          <span className="flex items-center gap-2.5 truncate">
            <Globe className="w-4 h-4 text-teal-600 shrink-0" />
            <span className="truncate font-medium">{ui.sidebar.language}</span>
          </span>
          <span className="flex items-center gap-1 text-xs font-medium text-sky-700 bg-sky-50 px-2 py-0.5 rounded-full">
            {current.native}
            <ChevronDown className="w-3 h-3" />
          </span>
        </button>
      ) : variant === 'input' ? (
        <button
          type="button"
          onClick={() => setOpen((o) => !o)}
          title={ui.sidebar.selectLanguageTitle}
          className="flex items-center gap-1 px-2.5 py-1.5 rounded-xl text-xs font-medium text-slate-600 hover:text-slate-900 hover:bg-slate-100 transition-colors border border-transparent hover:border-slate-200"
        >
          <Globe className="w-3.5 h-3.5 text-teal-600" />
          <span className="hidden sm:inline">{current.label}</span>
          <ChevronDown className="w-3 h-3 text-slate-400" />
        </button>
      ) : (
        <button
          type="button"
          onClick={() => setOpen((o) => !o)}
          title={ui.sidebar.switchLanguageTitle}
          className="flex items-center gap-1.5 px-2.5 py-1 rounded-full text-xs font-medium bg-slate-100 hover:bg-sky-50 text-slate-700 hover:text-sky-700 border border-slate-200/80 transition-colors"
        >
          <Globe className="w-3.5 h-3.5 text-teal-600" />
          <span>{current.label}</span>
          <ChevronDown className="w-3 h-3 text-slate-400" />
        </button>
      )}

      {open && (
        <div
          className={`absolute ${menuPosition} z-40 min-w-[168px] bg-white rounded-xl shadow-lg border border-slate-200/90 py-1.5 animate-fade-slide-up`}
        >
          {LANGUAGES.map((lang) => {
            const active = lang.code === language
            return (
              <button
                key={lang.code}
                type="button"
                onClick={() => {
                  onChange(lang.code)
                  setOpen(false)
                }}
                className={`w-full flex items-center justify-between px-3 py-2 text-xs text-left transition-colors ${
                  active
                    ? 'bg-sky-50 text-sky-800 font-semibold'
                    : 'text-slate-700 hover:bg-slate-50'
                }`}
              >
                <span className="flex flex-col">
                  <span>{lang.label}</span>
                  {lang.native !== lang.label && (
                    <span className="text-[11px] text-slate-400 font-normal">{lang.native}</span>
                  )}
                </span>
                {active && <Check className="w-3.5 h-3.5 text-sky-600" />}
              </button>
            )
          })}
        </div>
      )}
    </div>
  )
}
