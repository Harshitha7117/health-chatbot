import React from 'react'
import { ShieldCheck, AlertCircle, AlertTriangle, OctagonAlert } from 'lucide-react'
import { getUiText } from '../utils/i18n'

const LEVEL_STYLES = {
  Low: {
    pill: 'bg-emerald-50 text-emerald-800 border-emerald-200',
    dot: 'bg-emerald-500',
    box: 'bg-emerald-50/60 border-emerald-200/80',
    icon: ShieldCheck,
    iconColor: 'text-emerald-600',
  },
  Moderate: {
    pill: 'bg-amber-50 text-amber-800 border-amber-200',
    dot: 'bg-amber-500',
    box: 'bg-amber-50/60 border-amber-200/80',
    icon: AlertCircle,
    iconColor: 'text-amber-600',
  },
  High: {
    pill: 'bg-orange-50 text-orange-800 border-orange-200',
    dot: 'bg-orange-500',
    box: 'bg-orange-50/70 border-orange-200/90',
    icon: AlertTriangle,
    iconColor: 'text-orange-600',
  },
  Emergency: {
    pill: 'bg-red-600 text-white border-red-700',
    dot: 'bg-white',
    box: 'bg-red-50 border-red-300',
    icon: OctagonAlert,
    iconColor: 'text-red-600',
  },
}

export default function SeverityBadge({ severity, compact = false, language = 'en' }) {
  if (!severity) return null

  const ui = getUiText(language)
  const level = typeof severity === 'string' ? severity : severity.level
  const displayLevel = ui.severity.levels[level] || level
  const style = LEVEL_STYLES[level] || LEVEL_STYLES.Low
  const Icon = style.icon

  if (compact || typeof severity === 'string') {
    return (
      <span
        className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold border ${style.pill}`}
      >
        <span className={`w-1.5 h-1.5 rounded-full ${style.dot}`} />
        {displayLevel}
      </span>
    )
  }

  return (
    <div className={`rounded-xl border p-3.5 ${style.box}`}>
      <div className="flex flex-wrap items-center justify-between gap-2 mb-1.5">
        <div className="flex items-center gap-2">
          <Icon className={`w-4 h-4 ${style.iconColor} shrink-0`} />
          <span className="text-xs font-semibold uppercase tracking-wide text-slate-600">
            {ui.severity.title}
          </span>
        </div>
        <span
          className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold border ${style.pill}`}
        >
          <span className={`w-1.5 h-1.5 rounded-full ${style.dot}`} />
          {displayLevel}
        </span>
      </div>

      <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">{severity.explanation}</p>

      {severity.immediate_actions && severity.immediate_actions.length > 0 && (
        <ul className="mt-2.5 space-y-1">
          {severity.immediate_actions.map((action, idx) => (
            <li
              key={idx}
              className={`text-xs flex items-start gap-2 ${level === 'Emergency' ? 'text-red-900 font-medium' : 'text-slate-600'
                }`}
            >
              <span className="mt-1 w-1.5 h-1.5 rounded-full bg-current shrink-0 opacity-70" />
              <span>{action}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
