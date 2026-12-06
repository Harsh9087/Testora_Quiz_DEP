"use client";

import React from "react";
import Link from "next/link";
import { Database, ExternalLink, FileText, Layers, Sparkles } from "lucide-react";
import QuestionBankManager from "@/app/dashboard/teacher/_components/QuestionBankManager";

export default function AdminQuestionBankPage() {
  return (
    <div className="space-y-6 animate-fadeIn pb-16">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-200 dark:border-slate-800 pb-4">
        <div>
          <span className="text-[11px] font-bold uppercase tracking-wider text-blue-600 dark:text-blue-400 block">
            SUPER ADMIN QUESTION REPOSITORY
          </span>
          <h1 className="text-xl sm:text-2xl font-black text-slate-900 dark:text-white tracking-tight flex items-center gap-2">
            <Database className="w-5 h-5 text-blue-600 dark:text-blue-400" />
            <span>Question Bank Sets &amp; Practice Repository</span>
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1 max-w-2xl">
            Inspect all 50 verified Question Bank sets (2,500 curated questions), separated Answer Keys &amp; Solutions, PDF &amp; Word DOCX exports, and custom question pools across Student and Teacher portals.
          </p>
        </div>

        <div className="flex items-center gap-2 flex-wrap">
          <Link
            href="/dashboard/student?tab=question-bank"
            target="_blank"
            className="px-3.5 py-2 rounded-xl bg-blue-50 dark:bg-blue-950/60 hover:bg-blue-100 dark:hover:bg-blue-900/60 text-blue-700 dark:text-blue-300 text-xs font-bold transition-all flex items-center gap-1.5 border border-blue-200 dark:border-blue-800"
          >
            <ExternalLink className="w-3.5 h-3.5" />
            <span>View Student Portal</span>
          </Link>
          <Link
            href="/dashboard/teacher?tab=bank"
            target="_blank"
            className="px-3.5 py-2 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 hover:bg-indigo-100 dark:hover:bg-indigo-900/60 text-indigo-700 dark:text-indigo-300 text-xs font-bold transition-all flex items-center gap-1.5 border border-indigo-200 dark:border-indigo-800"
          >
            <ExternalLink className="w-3.5 h-3.5" />
            <span>View Teacher Portal</span>
          </Link>
        </div>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <div className="p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 shadow-2xs">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 flex items-center gap-1">
            <Layers className="w-3 h-3 text-blue-500" />
            <span>Curated Sets</span>
          </div>
          <div className="text-xl font-black text-slate-900 dark:text-white mt-0.5">50 Sets</div>
        </div>
        <div className="p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 shadow-2xs">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 flex items-center gap-1">
            <Sparkles className="w-3 h-3 text-emerald-500" />
            <span>Verified Questions</span>
          </div>
          <div className="text-xl font-black text-emerald-600 dark:text-emerald-400 mt-0.5">2,500+ Qs</div>
        </div>
        <div className="p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 shadow-2xs">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 flex items-center gap-1">
            <FileText className="w-3 h-3 text-purple-500" />
            <span>Export Formats</span>
          </div>
          <div className="text-xl font-black text-purple-600 dark:text-purple-400 mt-0.5">PDF &amp; Word</div>
        </div>
        <div className="p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 shadow-2xs">
          <div className="text-[10px] font-bold uppercase tracking-wider text-slate-500 flex items-center gap-1">
            <Database className="w-3 h-3 text-amber-500" />
            <span>Topic Domains</span>
          </div>
          <div className="text-xl font-black text-amber-600 dark:text-amber-400 mt-0.5">14 Categories</div>
        </div>
      </div>

      <QuestionBankManager />
    </div>
  );
}
