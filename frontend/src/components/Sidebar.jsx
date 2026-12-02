import React from 'react'
import {
  HeartPulse,
  Plus,
  MessageSquare,
  UserCircle2,
  ClipboardList,
  FileText,
  BookOpen,
  Pill,
  Settings,
  PanelLeftClose,
  Trash2,
  X,
} from 'lucide-react'
import LanguageSelector from './LanguageSelector'
import { getUiText } from '../utils/i18n'

export default function Sidebar({
  collapsed,
  onToggleCollapse,
  mobileOpen,
  onCloseMobile,
  sessions = [],
  activeSessionId,
  onNewChat,
  onSelectSession,
  onDeleteSession,
  onOpenPanel,
  language,
  onLanguageChange,
  hasProfile,
}) {
  const ui = getUiText(language)
  const navItems = [
    {
      id: 'profile',
      label: ui.sidebar.profile,
      icon: UserCircle2,
      badge: hasProfile ? ui.sidebar.saved : null,
    },
    { id: 'history', label: ui.sidebar.history, icon: ClipboardList },
    { id: 'reports', label: ui.sidebar.reports, icon: FileText },
    { id: 'diseases', label: ui.sidebar.diseases, icon: BookOpen },
    { id: 'medicines', label: ui.sidebar.medicines, icon: Pill },
  ]

  const sidebarContent = (
    <div className="flex flex-col h-full bg-slate-50/90 border-r border-slate-200/80 select-none">
      {/* Brand Header */}
      <div className="flex items-center justify-between px-3.5 py-3.5 border-b border-slate-200/70">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-8 h-8 rounded-xl bg-gradient-to-br from-sky-500 to-teal-500 text-white flex items-center justify-center shrink-0 shadow-2xs">
            <HeartPulse className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <span className="block text-sm font-bold text-slate-900 truncate leading-tight">
              AI HealthMate
            </span>
            <span className="block text-[10px] text-teal-700 font-medium truncate">
              {ui.sidebar.subtitle}
            </span>
          </div>
        </div>

        {/* Desktop collapse */}
        <button
          type="button"
          onClick={onToggleCollapse}
          title={ui.sidebar.collapse}
          className="hidden lg:flex p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200/60 transition-colors"
        >
          <PanelLeftClose className="w-4 h-4" />
        </button>

        {/* Mobile close */}
        <button
          type="button"
          onClick={onCloseMobile}
          title={ui.chat.dismiss}
          className="lg:hidden p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-200/60"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      {/* New Chat Button */}
      <div className="p-3">
        <button
          type="button"
          onClick={() => {
            onNewChat()
            onCloseMobile()
          }}
          className="w-full flex items-center justify-center gap-2 px-3 py-2.5 rounded-xl bg-white hover:bg-sky-50 text-slate-800 hover:text-sky-800 border border-slate-200/90 hover:border-sky-300 text-xs font-semibold shadow-2xs transition-all"
        >
          <Plus className="w-4 h-4 text-sky-600" />
          <span>{ui.newChat}</span>
        </button>
      </div>

      {/* Chat History */}
      <div className="flex-1 overflow-y-auto px-2.5 space-y-4">
        <div>
          <p className="px-2 pb-1.5 text-[10px] font-semibold uppercase tracking-wider text-slate-400">
            {ui.sidebar.chatHistory}
          </p>
          {sessions.length === 0 ? (
            <p className="px-2.5 py-2 text-xs text-slate-400 italic">{ui.sidebar.noChats}</p>
          ) : (
            <div className="space-y-0.5">
              {sessions.map((session) => {
                const active = session.id === activeSessionId
                return (
                  <div
                    key={session.id}
                    className={`group flex items-center justify-between gap-1 rounded-xl px-2.5 py-2 text-xs transition-colors ${
                      active
                        ? 'bg-sky-100/80 text-sky-900 font-semibold'
                        : 'text-slate-600 hover:bg-slate-200/50 hover:text-slate-900'
                    }`}
                  >
                    <button
                      type="button"
                      onClick={() => {
                        onSelectSession(session.id)
                        onCloseMobile()
                      }}
                      className="flex items-center gap-2 min-w-0 flex-1 text-left"
                    >
                      <MessageSquare className="w-3.5 h-3.5 shrink-0 opacity-60" />
                      <span className="truncate">{session.title}</span>
                    </button>
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation()
                        onDeleteSession(session.id)
                      }}
                      title={ui.sidebar.deleteChat}
                      className="opacity-0 group-hover:opacity-100 p-1 rounded-md text-slate-400 hover:text-red-600 hover:bg-white transition-all"
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>
                  </div>
                )
              })}
            </div>
          )}
        </div>

        {/* Healthcare Features Navigation (Opens Modals/Drawers on SAME page) */}
        <div className="pt-2 border-t border-slate-200/70">
          <p className="px-2 pb-1.5 text-[10px] font-semibold uppercase tracking-wider text-slate-400">
            {ui.sidebar.healthTools}
          </p>
          <div className="space-y-0.5">
            {navItems.map((item) => {
              const Icon = item.icon
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => {
                    onOpenPanel(item.id)
                    onCloseMobile()
                  }}
                  className="w-full flex items-center justify-between gap-2 px-2.5 py-2 rounded-xl text-xs font-medium text-slate-600 hover:bg-white hover:text-slate-900 hover:shadow-2xs transition-all"
                >
                  <span className="flex items-center gap-2.5 truncate">
                    <Icon className="w-4 h-4 text-teal-600 shrink-0" />
                    <span className="truncate">{item.label}</span>
                  </span>
                  {item.badge && (
                    <span className="px-1.5 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-[10px] font-semibold border border-emerald-200">
                      {item.badge}
                    </span>
                  )}
                </button>
              )
            })}
          </div>
        </div>
      </div>

      {/* Bottom Controls: Language Selector + Settings */}
      <div className="p-2.5 border-t border-slate-200/70 space-y-1 bg-slate-50">
        <LanguageSelector
          language={language}
          onChange={onLanguageChange}
          variant="sidebar"
        />

        <button
          type="button"
          onClick={() => {
            onOpenPanel('settings')
            onCloseMobile()
          }}
          className="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-sm font-medium text-slate-600 hover:bg-slate-100 hover:text-slate-900 transition-colors"
        >
          <Settings className="w-4 h-4 text-slate-500" />
          <span className="text-xs font-medium">{ui.sidebar.settings}</span>
        </button>
      </div>
    </div>
  )

  return (
    <>
      {/* Desktop Sidebar (~20–24% max, compact 260px) */}
      <aside
        className={`hidden lg:block shrink-0 transition-all duration-200 ease-out overflow-hidden ${
          collapsed ? 'w-0 border-r-0' : 'w-64'
        }`}
      >
        <div className="w-64 h-full">{sidebarContent}</div>
      </aside>

      {/* Mobile / Tablet Slide-over Drawer */}
      {mobileOpen && (
        <div className="fixed inset-0 z-50 lg:hidden flex">
          <div
            className="fixed inset-0 bg-slate-900/35 backdrop-blur-[1px]"
            onClick={onCloseMobile}
          />
          <div className="relative w-72 max-w-[82vw] h-full bg-slate-50 shadow-2xl z-10 animate-fade-slide-up">
            {sidebarContent}
          </div>
        </div>
      )}
    </>
  )
}
