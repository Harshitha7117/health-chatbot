import React, { useState } from 'react'
import { HelpCircle, Check } from 'lucide-react'
import { getUiText } from '../utils/i18n'

export default function FollowUpQuestions({
  questions = [],
  language = 'en',
  onSelectAnswer,
  disabled = false,
}) {
  const [submittedChoice, setSubmittedChoice] = useState(null)
  const ui = getUiText(language)

  if (!questions || questions.length === 0) return null

  const isLocked = disabled || submittedChoice !== null

  const handleChoose = (question, option) => {
    if (isLocked) return
    setSubmittedChoice(`${question.id}:${option}`)
    onSelectAnswer?.({
      questionId: question.id,
      field: question.field,
      answer: option,
    })
  }

  return (
    <div className="rounded-xl border border-sky-100 bg-sky-50/40 p-3.5 space-y-3">
      <div className="flex items-center gap-1.5 text-xs font-semibold text-sky-800">
        <HelpCircle className="w-3.5 h-3.5 text-sky-600" />
        <span>{ui.followUp.title}</span>
      </div>

      <div className="space-y-3">
        {questions.map((q) => (
          <div key={q.id} className="space-y-1.5">
            <p className="text-xs sm:text-sm font-medium text-slate-700">{q.question}</p>
            {q.options && q.options.length > 0 && (
              <div className="flex flex-wrap gap-1.5">
                {q.options.map((opt) => {
                  const key = `${q.id}:${opt}`
                  const isSelected = submittedChoice === key
                  return (
                    <button
                      key={opt}
                      type="button"
                      disabled={isLocked}
                      onClick={() => handleChoose(q, opt)}
                      className={`inline-flex items-center gap-1 px-3 py-1.5 rounded-full text-xs font-medium border transition-colors ${isSelected
                          ? 'bg-sky-600 text-white border-sky-600'
                          : 'bg-white text-sky-800 border-sky-200 hover:bg-sky-600 hover:text-white hover:border-sky-600'
                        } disabled:opacity-55 disabled:cursor-not-allowed`}
                    >
                      {isSelected && <Check className="w-3 h-3" />}
                      {opt}
                    </button>
                  )
                })}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
