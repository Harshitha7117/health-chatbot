import axios from 'axios'
import { getUiText } from '../utils/i18n'

const DEFAULT_API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export const getApiBaseUrl = () => {
  try {
    return localStorage.getItem('healthmate_api_url') || DEFAULT_API_BASE
  } catch {
    return DEFAULT_API_BASE
  }
}

export const setApiBaseUrl = (url) => {
  const cleaned = (url || '').trim().replace(/\/+$/, '')
  try {
    if (cleaned) {
      localStorage.setItem('healthmate_api_url', cleaned)
    } else {
      localStorage.removeItem('healthmate_api_url')
    }
  } catch {
    // ignore storage errors
  }
  api.defaults.baseURL = getApiBaseUrl()
}

export const api = axios.create({
  baseURL: getApiBaseUrl(),
  timeout: 25000,
  headers: {
    'Content-Type': 'application/json',
  },
})

api.interceptors.request.use((config) => {
  config.baseURL = getApiBaseUrl()
  return config
})

export const formatApiError = (error, language = 'en') => {
  const errCopy = getUiText(language).errors
  if (error?.response?.data?.detail) {
    return typeof error.response.data.detail === 'string'
      ? error.response.data.detail
      : errCopy.generic
  }
  if (error?.code === 'ERR_NETWORK' || error?.message?.includes('Network Error')) {
    return errCopy.network
  }
  if (error?.code === 'ECONNABORTED') {
    return errCopy.timeout
  }
  return error?.message || errCopy.generic
}

export const checkBackendHealth = async () => {
  const { data } = await api.get('/api/health')
  return data
}

export const sendChatMessage = async ({
  sessionId,
  message,
  language,
  profileContext,
  questionId,
  followUpField,
  followUpAnswer,
}) => {
  const payload = {
    session_id: sessionId || null,
    message,
    language: language || 'en',
    profile_context: profileContext?.consent_given ? profileContext : null,
  }
  if (questionId) payload.question_id = questionId
  if (followUpField) payload.follow_up_field = followUpField
  if (followUpAnswer) payload.follow_up_answer = followUpAnswer

  const { data } = await api.post('/api/chat', payload)
  return data
}

export const updateExtractedSymptoms = async ({
  sessionId,
  symptoms,
  duration,
  severityHint,
  language,
  profileContext,
}) => {
  const { data } = await api.post('/api/chat/update-symptoms', {
    session_id: sessionId,
    symptoms,
    duration: duration || null,
    severity_hint: severityHint || null,
    language: language || 'en',
    profile_context: profileContext?.consent_given ? profileContext : null,
  })
  return data
}

export const fetchSessions = async () => {
  const { data } = await api.get('/api/sessions')
  return Array.isArray(data) ? data : data.sessions || []
}

export const fetchSessionMessages = async (sessionId) => {
  const { data } = await api.get(`/api/sessions/${sessionId}/messages`)
  return Array.isArray(data) ? data : data.messages || []
}

export const fetchSessionDetail = async (sessionId) => {
  const { data } = await api.get(`/api/sessions/${sessionId}/messages`)
  return {
    sessionId: data.session_id || sessionId,
    language: data.language || 'en',
    messages: Array.isArray(data) ? data : data.messages || [],
  }
}

export const updateSessionLanguageApi = async (sessionId, language) => {
  const { data } = await api.patch(`/api/sessions/${sessionId}/language`, { language })
  return data
}

export const deleteSession = async (sessionId) => {
  const { data } = await api.delete(`/api/sessions/${sessionId}`)
  return data
}
export const deleteSessionById = deleteSession

export const clearAllSessions = async () => {
  const { data } = await api.delete('/api/sessions')
  return data
}
export const clearAllSessionsApi = clearAllSessions

export const fetchSymptomCatalog = async (language = 'en') => {
  const { data } = await api.get('/api/symptoms/catalog', { params: { lang: language } })
  return Array.isArray(data) ? data : data.symptoms || []
}

export const analyzeMedicalReport = async ({
  file,
  manualText,
  additionalNotes,
  sessionId,
  language = 'en',
}) => {
  const formData = new FormData()
  formData.append('file', file)
  const notes = (manualText ?? additionalNotes ?? '').trim()
  if (notes) {
    formData.append('manual_text', notes)
  }
  if (sessionId) {
    formData.append('session_id', sessionId)
  }
  formData.append('language', language || 'en')
  const { data } = await api.post('/api/reports/analyze', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return data
}
export const uploadMedicalReport = analyzeMedicalReport

export const fetchReports = async () => {
  const { data } = await api.get('/api/reports')
  return Array.isArray(data) ? data : data.reports || []
}

export const deleteReport = async (reportId) => {
  const { data } = await api.delete(`/api/reports/${reportId}`)
  return data
}
export const deleteReportById = deleteReport

export const searchMedicines = async (query = '', language = 'en') => {
  const { data } = await api.get('/api/medicines', { params: { q: query, lang: language } })
  return Array.isArray(data) ? data : data.medicines || []
}
export const searchMedicinesApi = searchMedicines

export const searchDiseases = async (query = '', language = 'en') => {
  const { data } = await api.get('/api/diseases', { params: { q: query, lang: language } })
  return Array.isArray(data) ? data : data.diseases || []
}
export const searchDiseasesApi = searchDiseases

export const fetchHealthProfile = async () => {
  const { data } = await api.get('/api/profile')
  return data
}

export const saveHealthProfile = async (profile) => {
  const { data } = await api.put('/api/profile', profile)
  return data
}
export const saveHealthProfileApi = saveHealthProfile

export const deleteHealthProfile = async () => {
  const { data } = await api.delete('/api/profile')
  return data
}
export const deleteHealthProfileApi = deleteHealthProfile

export const fetchSymptomHistory = async () => {
  const { data } = await api.get('/api/history')
  return Array.isArray(data) ? data : data.history || []
}

export const deleteSymptomHistoryItem = async (recordId) => {
  const { data } = await api.delete(`/api/history/${recordId}`)
  return data
}
export const deleteSymptomHistoryApi = deleteSymptomHistoryItem

export const clearSymptomHistory = async () => {
  const { data } = await api.delete('/api/history')
  return data
}
export const clearSymptomHistoryApi = clearSymptomHistory

export default api
