import React, { useState, useEffect, useCallback } from 'react'
import {
  X,
  ClipboardList,
  Trash2,
  Clock,
  ChevronDown,
  ChevronUp,
  MessageSquare,
  AlertCircle,
  Loader2,
  RefreshCw,
} from 'lucide-react'
import {
  fetchSymptomHistory,
  deleteSymptomHistoryItem,
  clearSymptomHistory,
  formatApiError,
} from '../services/api'
import SeverityBadge from './SeverityBadge'
import { getUiText } from '../utils/i18n'

export default function SymptomHistoryPanel({
  isOpen,
  onClose,
  onOpenSession,
  language = 'en',
}) {
  const ui = getUiText(language)
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(false)
  const [loadError, setLoadError] = useState('')
  const [actionError, setActionError] = useState('')
  const [deletingId, setDeletingId] = useState(null)
  const [confirmClearAll, setConfirmClearAll] = useState(false)
  const [clearingAll, setClearingAll] = useState(false)
  const [expandedId, setExpandedId] = useState(null)

  const loadHistory = useCallback(async () => {
    setLoading(true)
    setLoadError('')
    try {
      const list = await fetchSymptomHistory()
      setRecords(list)
    } catch (err) {
      setLoadError(formatApiError(err, language))
    } finally {
      setLoading(false)
    }
  }, [language])

  useEffect(() => {
    if (isOpen) {
      setActionError('')
      setConfirmClearAll(false)
      loadHistory()
    }
  }, [isOpen, loadHistory])

  if (!isOpen) return null

  const isBusy = loading || clearingAll || deletingId !== null

  const handleDelete = async (id) => {
    if (isBusy) return
    setActionError('')
    setDeletingId(id)
    try {
      await deleteSymptomHistoryItem(id)
      if (expandedId === id) setExpandedId(null)
      await loadHistory()
    } catch (err) {
      setActionError(formatApiError(err, language))
    } finally {
      setDeletingId(null)
    }
  }

  const handleClearAll = async () => {
    if (isBusy) return
    setActionError('')
    setClearingAll(true)
    try {
      await clearSymptomHistory()
      setConfirmClearAll(false)
      setExpandedId(null)
      await loadHistory()
    } catch (err) {
      setActionError(formatApiError(err, language))
    } finally {
      setClearingAll(false)
    }
  }

  const formatDate = (iso) => {
    try {
      return new Date(iso).toLocaleString(undefined, {
        dateStyle: 'medium',
        timeStyle: 'short',
      })
    } catch {
      return iso
    }
  }

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-slate-900/35 backdrop-blur-[1px]">
      <div className="w-full max-w-lg bg-white h-full shadow-2xl flex flex-col animate-fade-slide-up">
        <div className="flex items-center justify-between px-5 py-4 border-b border-slate-100">
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl bg-teal-50 text-teal-600 flex items-center justify-center">
              <ClipboardList className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-semibold text-slate-900">{ui.history.title}</h2>
              <p className="text-xs text-slate-500">{ui.history.subtitle}</p>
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

        <div className="flex-1 overflow-y-auto p-5 space-y-3">
          {actionError && (
            <div className="rounded-xl bg-red-50 border border-red-200 px-3.5 py-2.5 text-xs text-red-700 flex items-start gap-2">
              <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
              <span>{actionError}</span>
            </div>
          )}

          {loading ? (
            <div className="flex items-center justify-center gap-2 py-10 text-xs text-slate-400">
              <Loader2 className="w-4 h-4 animate-spin text-teal-600" />
              <span>{ui.history.loading}</span>
            </div>
          ) : loadError ? (
            <div className="rounded-xl border border-red-200 bg-red-50/70 p-4 text-center space-y-2.5">
              <AlertCircle className="w-7 h-7 text-red-500 mx-auto" />
              <p className="text-xs font-medium text-red-800">{loadError}</p>
              <button
                type="button"
                onClick={loadHistory}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white border border-red-200 text-xs font-medium text-red-700 hover:bg-red-50 transition-colors"
              >
                <RefreshCw className="w-3.5 h-3.5" />
                {ui.history.retry}
              </button>
            </div>
          ) : records.length === 0 ? (
            <div className="text-center py-12 px-4">
              <ClipboardList className="w-10 h-10 text-slate-300 mx-auto mb-3" />
              <p className="text-sm font-medium text-slate-600">{ui.history.emptyTitle}</p>
              <p className="text-xs text-slate-400 mt-1">{ui.history.emptyDesc}</p>
            </div>
          ) : (
            <>
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs text-slate-500">
                  {records.length} {ui.history.recordedSuffix}
                </span>
                {!confirmClearAll && (
                  <button
                    type="button"
                    disabled={isBusy}
                    onClick={() => setConfirmClearAll(true)}
                    className="text-xs text-red-600 hover:text-red-700 hover:underline disabled:opacity-50 disabled:cursor-not-allowed"
                  >
                    {ui.history.clearAll}
                  </button>
                )}
              </div>

              {confirmClearAll && (
                <div className="rounded-xl border border-red-200 bg-red-50/70 p-3 flex flex-wrap items-center justify-between gap-2 text-xs animate-fade-slide-up">
                  <span className="text-red-800 font-medium">
                    {ui.history.confirmClearPrefix} {records.length} {ui.history.confirmClearSuffix}
                  </span>
                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      disabled={clearingAll}
                      onClick={() => setConfirmClearAll(false)}
                      className="px-2.5 py-1 rounded-lg bg-white border border-slate-200 text-slate-600 hover:bg-slate-50 disabled:opacity-50"
                    >
                      {ui.history.cancel}
                    </button>
                    <button
                      type="button"
                      disabled={clearingAll}
                      onClick={handleClearAll}
                      className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-red-600 hover:bg-red-700 text-white font-medium disabled:opacity-60"
                    >
                      {clearingAll && <Loader2 className="w-3 h-3 animate-spin" />}
                      {clearingAll ? ui.history.clearingBtn : ui.history.confirmClearBtn}
                    </button>
                  </div>
                </div>
              )}

              {records.map((rec) => {
                const isExpanded = expandedId === rec.id
                const isDeletingThis = deletingId === rec.id
                return (
                  <div
                    key={rec.id}
                    className="rounded-xl border border-slate-200/80 bg-white p-3.5 space-y-2.5 hover:border-sky-200 transition-colors"
                  >
                    <div className="flex items-start justify-between gap-2">
                      <button
                        type="button"
                        onClick={() => setExpandedId(isExpanded ? null : rec.id)}
                        className="flex-1 text-left space-y-1.5"
                      >
                        <div className="flex flex-wrap items-center gap-2">
                          <SeverityBadge severity={rec.severity} compact language={language} />
                          <span className="inline-flex items-center gap-1 text-[11px] text-slate-400">
                            <Clock className="w-3 h-3" />
                            {formatDate(rec.timestamp)}
                          </span>
                        </div>
                        <div className="flex flex-wrap gap-1 pt-0.5">
                          {(rec.symptoms || []).map((s, i) => (
                            <span
                              key={i}
                              className="px-2 py-0.5 rounded-full bg-sky-50 text-sky-800 text-[11px] font-medium"
                            >
                              {s}
                            </span>
                          ))}
                        </div>
                      </button>

                      <div className="flex items-center gap-1">
                        <button
                          type="button"
                          onClick={() => setExpandedId(isExpanded ? null : rec.id)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100"
                          aria-label="Toggle details"
                        >
                          {isExpanded ? (
                            <ChevronUp className="w-4 h-4" />
                          ) : (
                            <ChevronDown className="w-4 h-4" />
                          )}
                        </button>
                        <button
                          type="button"
                          disabled={isBusy}
                          onClick={() => handleDelete(rec.id)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-red-600 hover:bg-red-50 disabled:opacity-50 disabled:cursor-not-allowed"
                          title={ui.report.remove}
                        >
                          {isDeletingThis ? (
                            <Loader2 className="w-3.5 h-3.5 animate-spin text-red-500" />
                          ) : (
                            <Trash2 className="w-3.5 h-3.5" />
                          )}
                        </button>
                      </div>
                    </div>

                    {isExpanded && (
                      <div className="pt-2.5 border-t border-slate-100 space-y-2.5 text-xs animate-fade-slide-up">
                        {rec.duration && (
                          <p className="text-slate-600">
                            <strong className="text-slate-700">{ui.history.duration}</strong>{' '}
                            {rec.duration}
                          </p>
                        )}

                        {rec.possible_conditions?.length > 0 && (
                          <div>
                            <p className="font-semibold text-slate-700 mb-1">
                              {ui.history.possibleConditions}
                            </p>
                            <ul className="space-y-1">
                              {rec.possible_conditions.map((c, idx) => (
                                <li
                                  key={idx}
                                  className="flex items-center justify-between gap-2 bg-slate-50 rounded-lg px-2.5 py-1.5"
                                >
                                  <span className="text-slate-700 font-medium">{c.name}</span>
                                  <span className="text-[11px] text-teal-700">{c.likelihood}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}

                        {rec.doctor_recommendation && (
                          <div className="rounded-lg bg-sky-50/70 border border-sky-100 p-2.5">
                            <p className="font-semibold text-sky-900">
                              {ui.history.recommendedSpecialty} {rec.doctor_recommendation.specialty}
                            </p>
                            <p className="text-slate-600 mt-0.5">
                              {ui.history.urgency} {rec.doctor_recommendation.urgency}
                            </p>
                          </div>
                        )}

                        {rec.session_id && onOpenSession && (
                          <button
                            type="button"
                            onClick={() => {
                              onOpenSession(rec.session_id)
                              onClose()
                            }}
                            className="inline-flex items-center gap-1.5 text-xs font-medium text-sky-700 hover:text-sky-800"
                          >
                            <MessageSquare className="w-3.5 h-3.5" />
                            {ui.history.openConversation}
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                )
              })}
            </>
          )}
        </div>
      </div>
    </div>
  )
}
