import React, { useState, useRef, useEffect, useCallback } from 'react'
import {
  X,
  UploadCloud,
  FileText,
  Image as ImageIcon,
  Loader2,
  Trash2,
  CheckCircle2,
  AlertCircle,
  RefreshCw,
} from 'lucide-react'
import {
  analyzeMedicalReport,
  fetchReports,
  deleteReport,
  formatApiError,
} from '../services/api'
import ReportAnalysisCard from './ReportAnalysisCard'
import { getUiText } from '../utils/i18n'

export default function ReportUploader({
  isOpen,
  onClose,
  sessionId,
  language = 'en',
  onReportAnalyzed,
}) {
  const ui = getUiText(language)
  const [selectedFile, setSelectedFile] = useState(null)
  const [previewUrl, setPreviewUrl] = useState(null)
  const [manualText, setManualText] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [savedReports, setSavedReports] = useState([])
  const [loadingReports, setLoadingReports] = useState(false)
  const [reportsError, setReportsError] = useState('')
  const [deletingReportId, setDeletingReportId] = useState(null)
  const fileInputRef = useRef(null)

  const loadSavedReports = useCallback(async () => {
    setLoadingReports(true)
    setReportsError('')
    try {
      const list = await fetchReports()
      setSavedReports(list)
    } catch (err) {
      setReportsError(formatApiError(err, language))
    } finally {
      setLoadingReports(false)
    }
  }, [language])

  useEffect(() => {
    if (isOpen) {
      loadSavedReports()
    }
  }, [isOpen, loadSavedReports])

  useEffect(() => {
    return () => {
      if (previewUrl) URL.revokeObjectURL(previewUrl)
    }
  }, [previewUrl])

  if (!isOpen) return null

  const handleFileChange = (file) => {
    setError('')
    setAnalysis(null)
    if (!file) return

    const ext = file.name.split('.').pop()?.toLowerCase()
    if (!['pdf', 'jpg', 'jpeg', 'png'].includes(ext)) {
      setError(ui.report.invalidType)
      return
    }
    if (file.size > 10 * 1024 * 1024) {
      setError(ui.report.maxSize)
      return
    }

    if (previewUrl) URL.revokeObjectURL(previewUrl)
    setSelectedFile(file)
    if (file.type.startsWith('image/')) {
      setPreviewUrl(URL.createObjectURL(file))
    } else {
      setPreviewUrl(null)
    }
  }

  const handleAnalyze = async () => {
    if (!selectedFile || loading) return
    setLoading(true)
    setError('')
    try {
      const result = await analyzeMedicalReport({
        file: selectedFile,
        manualText,
        sessionId,
        language,
      })
      setAnalysis(result)
      onReportAnalyzed?.(result)
      await loadSavedReports()
    } catch (err) {
      setError(formatApiError(err, language))
    } finally {
      setLoading(false)
    }
  }

  const handleDeleteSaved = async (id) => {
    if (deletingReportId !== null || loadingReports) return
    setReportsError('')
    setDeletingReportId(id)
    try {
      await deleteReport(id)
      if (analysis?.id === id) setAnalysis(null)
      await loadSavedReports()
    } catch (err) {
      setReportsError(formatApiError(err, language))
    } finally {
      setDeletingReportId(null)
    }
  }

  const handleReset = () => {
    if (previewUrl) URL.revokeObjectURL(previewUrl)
    setSelectedFile(null)
    setPreviewUrl(null)
    setManualText('')
    setAnalysis(null)
    setError('')
  }

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-slate-900/35 backdrop-blur-[1px]">
      <div className="w-full max-w-xl bg-white h-full shadow-2xl flex flex-col animate-fade-slide-up">
        {/* Header */}
        <div className="flex items-center justify-between px-5 py-4 border-b border-slate-100">
          <div>
            <h2 className="text-base font-semibold text-slate-900">{ui.report.title}</h2>
            <p className="text-xs text-slate-500">{ui.report.subtitle}</p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Body */}
        <div className="flex-1 overflow-y-auto p-5 space-y-5">
          {/* Dropzone */}
          <div
            onClick={() => fileInputRef.current?.click()}
            onDragOver={(e) => e.preventDefault()}
            onDrop={(e) => {
              e.preventDefault()
              const file = e.dataTransfer.files?.[0]
              if (file) handleFileChange(file)
            }}
            className="cursor-pointer rounded-2xl border-2 border-dashed border-slate-200 hover:border-sky-400 bg-slate-50/60 hover:bg-sky-50/30 p-6 text-center transition-colors"
          >
            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf,.jpg,.jpeg,.png"
              className="hidden"
              onChange={(e) => handleFileChange(e.target.files?.[0])}
            />
            <div className="w-11 h-11 rounded-xl bg-sky-100/80 text-sky-600 flex items-center justify-center mx-auto mb-3">
              <UploadCloud className="w-5 h-5" />
            </div>
            <p className="text-sm font-medium text-slate-700">{ui.report.dropTitle}</p>
            <p className="text-xs text-slate-400 mt-1">{ui.report.dropSubtitle}</p>
          </div>

          {/* Selected File Preview */}
          {selectedFile && (
            <div className="rounded-xl border border-slate-200 bg-white p-3.5 space-y-3">
              <div className="flex items-center justify-between gap-3">
                <div className="flex items-center gap-2.5 min-w-0">
                  <div className="w-9 h-9 rounded-lg bg-teal-50 text-teal-600 flex items-center justify-center shrink-0">
                    {selectedFile.type.startsWith('image/') ? (
                      <ImageIcon className="w-4 h-4" />
                    ) : (
                      <FileText className="w-4 h-4" />
                    )}
                  </div>
                  <div className="min-w-0">
                    <p className="text-xs font-semibold text-slate-800 truncate">
                      {selectedFile.name}
                    </p>
                    <p className="text-[11px] text-slate-400">
                      {(selectedFile.size / 1024).toFixed(1)} KB
                    </p>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={handleReset}
                  className="text-xs text-slate-400 hover:text-red-600 px-2 py-1 rounded-lg hover:bg-red-50"
                >
                  {ui.report.remove}
                </button>
              </div>

              {previewUrl && (
                <div className="rounded-lg overflow-hidden border border-slate-200 bg-slate-50 max-h-56 flex items-center justify-center">
                  <img
                    src={previewUrl}
                    alt="Medical report preview"
                    className="max-h-56 object-contain"
                  />
                </div>
              )}

              <div>
                <label className="block text-xs font-medium text-slate-600 mb-1">
                  {ui.report.manualLabel}
                </label>
                <textarea
                  rows={2}
                  value={manualText}
                  onChange={(e) => setManualText(e.target.value)}
                  placeholder={ui.report.manualPlaceholder}
                  className="w-full rounded-xl border border-slate-200 px-3 py-2 text-xs text-slate-800 focus:outline-none focus:border-sky-400"
                />
              </div>

              <button
                type="button"
                disabled={loading}
                onClick={handleAnalyze}
                className="w-full inline-flex items-center justify-center gap-2 py-2.5 px-4 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs sm:text-sm font-semibold transition-colors disabled:opacity-60"
              >
                {loading ? (
                  <>
                    <Loader2 className="w-4 h-4 animate-spin" />
                    {ui.report.analyzingBtn}
                  </>
                ) : (
                  <>
                    <CheckCircle2 className="w-4 h-4" />
                    {ui.report.analyzeBtn}
                  </>
                )}
              </button>
            </div>
          )}

          {error && (
            <div className="rounded-xl bg-red-50 border border-red-200 px-3.5 py-2.5 text-xs text-red-700 flex items-start gap-2">
              <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
              <span>{error}</span>
            </div>
          )}

          {/* Analysis Result */}
          {analysis && <ReportAnalysisCard analysis={analysis} language={language} />}

          {/* Previously Uploaded Reports */}
          <div className="pt-2 space-y-2.5">
            <div className="flex items-center justify-between">
              <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                {ui.report.recentReports}
              </h3>
              {reportsError && (
                <button
                  type="button"
                  onClick={loadSavedReports}
                  className="inline-flex items-center gap-1 text-[11px] font-medium text-sky-700 hover:text-sky-800"
                >
                  <RefreshCw className="w-3 h-3" />
                  {ui.report.retry}
                </button>
              )}
            </div>

            {reportsError && (
              <div className="rounded-xl bg-red-50 border border-red-200 px-3.5 py-2.5 text-xs text-red-700 flex items-start gap-2">
                <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
                <span>{reportsError}</span>
              </div>
            )}

            {loadingReports ? (
              <div className="flex items-center gap-2 py-3 text-xs text-slate-400">
                <Loader2 className="w-3.5 h-3.5 animate-spin text-sky-600" />
                <span>{ui.report.loadingReports}</span>
              </div>
            ) : savedReports.length > 0 ? (
              <div className="space-y-2">
                {savedReports.map((rep) => {
                  const isDeleting = deletingReportId === rep.id
                  return (
                    <div
                      key={rep.id}
                      className="flex items-center justify-between gap-2 rounded-xl border border-slate-200/80 bg-slate-50/70 px-3 py-2.5"
                    >
                      <button
                        type="button"
                        onClick={() => setAnalysis(rep)}
                        className="flex items-center gap-2.5 text-left min-w-0 flex-1"
                      >
                        <FileText className="w-4 h-4 text-sky-600 shrink-0" />
                        <div className="min-w-0">
                          <p className="text-xs font-semibold text-slate-800 truncate">
                            {rep.filename}
                          </p>
                          <p className="text-[11px] text-slate-500">
                            {rep.tests?.length || 0} {ui.report.tableTest} •{' '}
                            {rep.abnormal_values?.length || 0} {ui.report.flaggedSuffix}
                          </p>
                        </div>
                      </button>
                      <button
                        type="button"
                        disabled={deletingReportId !== null}
                        onClick={() => handleDeleteSaved(rep.id)}
                        className="p-1.5 rounded-lg text-slate-400 hover:text-red-600 hover:bg-red-50 disabled:opacity-50 disabled:cursor-not-allowed"
                        title={ui.report.remove}
                      >
                        {isDeleting ? (
                          <Loader2 className="w-3.5 h-3.5 animate-spin text-red-500" />
                        ) : (
                          <Trash2 className="w-3.5 h-3.5" />
                        )}
                      </button>
                    </div>
                  )
                })}
              </div>
            ) : (
              !reportsError && <p className="text-xs text-slate-400 italic">{ui.report.noReports}</p>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
