import React from 'react'
import { FileText, AlertTriangle, CheckCircle2, Info, Sparkles } from 'lucide-react'
import { getUiText } from '../utils/i18n'

const STATUS_BADGE = {
  Normal: 'bg-emerald-50 text-emerald-700 border-emerald-200',
  High: 'bg-red-50 text-red-700 border-red-200',
  Low: 'bg-amber-50 text-amber-800 border-amber-200',
  Borderline: 'bg-orange-50 text-orange-700 border-orange-200',
  Unavailable: 'bg-slate-100 text-slate-600 border-slate-200',
}

export default function ReportAnalysisCard({ analysis, language = 'en' }) {
  if (!analysis) return null

  const ui = getUiText(language)
  const abnormalCount = analysis.abnormal_values?.length || 0

  return (
    <div className="rounded-xl border border-slate-200 bg-white overflow-hidden space-y-3 p-3.5">
      <div className="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-slate-100">
        <div className="flex items-center gap-2 min-w-0">
          <div className="w-8 h-8 rounded-lg bg-sky-50 text-sky-600 flex items-center justify-center shrink-0">
            <FileText className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <h4 className="text-xs sm:text-sm font-semibold text-slate-800 truncate">
              {analysis.filename}
            </h4>
            <span className="text-[11px] text-slate-400">
              {analysis.file_type} {ui.report.cardSubtitle}
            </span>
          </div>
        </div>

        {analysis.tests?.length > 0 && (
          <span
            className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-semibold border ${
              abnormalCount > 0
                ? 'bg-amber-50 text-amber-800 border-amber-200'
                : 'bg-emerald-50 text-emerald-700 border-emerald-200'
            }`}
          >
            {abnormalCount > 0 ? (
              <>
                <AlertTriangle className="w-3 h-3" />
                {abnormalCount} {ui.report.flaggedSuffix}
              </>
            ) : (
              <>
                <CheckCircle2 className="w-3 h-3" />
                {ui.report.allWithinRange}
              </>
            )}
          </span>
        )}
      </div>

      <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">
        {analysis.extracted_summary}
      </p>

      {analysis.ai_explanation && (
        <div className="rounded-lg bg-teal-50/55 border border-teal-100 p-3 space-y-1">
          <div className="flex items-center gap-1.5 text-[11px] font-semibold text-teal-800">
            <Sparkles className="w-3.5 h-3.5 text-teal-600" />
            <span>{ui.report.aiExplanationTitle}</span>
          </div>
          <p className="text-xs text-slate-700 leading-relaxed whitespace-pre-line">
            {analysis.ai_explanation}
          </p>
        </div>
      )}

      {analysis.extraction_notes && (
        <div className="flex items-start gap-2 rounded-lg bg-sky-50/70 border border-sky-100 p-2.5 text-xs text-sky-900">
          <Info className="w-4 h-4 text-sky-600 shrink-0 mt-0.5" />
          <span>{analysis.extraction_notes}</span>
        </div>
      )}

      {analysis.tests && analysis.tests.length > 0 && (
        <div className="overflow-x-auto rounded-lg border border-slate-200/80">
          <table className="w-full text-left text-xs">
            <thead className="bg-slate-50 text-slate-500 border-b border-slate-200/80">
              <tr>
                <th className="py-2 px-2.5 font-semibold">{ui.report.tableTest}</th>
                <th className="py-2 px-2.5 font-semibold">{ui.report.tableObserved}</th>
                <th className="py-2 px-2.5 font-semibold hidden sm:table-cell">
                  {ui.report.tableReference}
                </th>
                <th className="py-2 px-2.5 font-semibold">{ui.report.tableStatus}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {analysis.tests.map((test, idx) => (
                <tr
                  key={idx}
                  className={test.status !== 'Normal' ? 'bg-amber-50/25' : 'bg-white'}
                >
                  <td className="py-2 px-2.5 align-top">
                    <div className="font-medium text-slate-800">{test.name}</div>
                    <div className="text-[11px] text-slate-500 mt-0.5 leading-snug">
                      {test.explanation}
                    </div>
                  </td>
                  <td className="py-2 px-2.5 align-top whitespace-nowrap font-semibold text-slate-800">
                    {test.observed_value}{' '}
                    <span className="text-[11px] font-normal text-slate-400">{test.unit}</span>
                  </td>
                  <td className="py-2 px-2.5 align-top text-slate-500 hidden sm:table-cell">
                    {test.reference_range}
                  </td>
                  <td className="py-2 px-2.5 align-top">
                    <span
                      className={`inline-block px-2 py-0.5 rounded-full text-[11px] font-medium border ${
                        STATUS_BADGE[test.status] || STATUS_BADGE.Normal
                      }`}
                    >
                      {ui.report.statusLabels[test.status] || test.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <p className="text-[11px] text-slate-500 bg-slate-50 rounded-lg px-2.5 py-2 border border-slate-100">
        <strong>{ui.report.disclaimerLabel}</strong> {analysis.disclaimer}
      </p>
    </div>
  )
}
