"use client";

import React from "react";
import Link from "next/link";
import {
  ArrowRight,
  BookOpen,
  ClipboardList,
  Database,
  Download,
  FileText,
  GraduationCap,
  Lock,
} from "lucide-react";
import { getApiBase } from "@/lib/api";

export interface LiveResourceInfo {
  resource_type: string;
  resource_id: string;
  available?: boolean;
  title?: string;
  category?: string;
  exam_code?: string;
  is_paid?: boolean;
  credit_cost?: number;
  price_inr?: number;
  is_unlocked?: boolean;
  has_docx?: boolean;
  pages_count?: number;
  total_questions?: number;
  duration_minutes?: number;
  pdf_url?: string | null;
  docx_url?: string | null;
}

export function RichResourceCard({
  resource,
  fallbackTitle,
  token,
}: {
  resource: LiveResourceInfo;
  fallbackTitle?: string;
  token?: string | null;
}) {
  const apiBase = getApiBase();
  const title = resource.title || fallbackTitle || "Learning Resource";
  const rt = (resource.resource_type || "").toLowerCase();
  const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
  const tokenParam = activeToken ? `&token=${encodeURIComponent(activeToken)}` : "";

  const badgeMap: Record<string, { label: string; color: string; icon: React.ReactNode }> = {
    study_material: {
      label: "Study Notes",
      color: "bg-purple-100 text-purple-700 dark:bg-purple-950/70 dark:text-purple-300",
      icon: <BookOpen className="w-3.5 h-3.5" />,
    },
    question_bank_set: {
      label: "Question Bank",
      color: "bg-indigo-100 text-indigo-700 dark:bg-indigo-950/70 dark:text-indigo-300",
      icon: <Database className="w-3.5 h-3.5" />,
    },
    mock_test: {
      label: "Mock Test",
      color: "bg-blue-100 text-blue-700 dark:bg-blue-950/70 dark:text-blue-300",
      icon: <GraduationCap className="w-3.5 h-3.5" />,
    },
    exam: {
      label: "Assessment / Exam",
      color: "bg-emerald-100 text-emerald-700 dark:bg-emerald-950/70 dark:text-emerald-300",
      icon: <ClipboardList className="w-3.5 h-3.5" />,
    },
  };
  const b = badgeMap[rt] || {
    label: "Resource",
    color: "bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-300",
    icon: <FileText className="w-3.5 h-3.5" />,
  };

  return (
    <div className="mt-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900/90 p-3 shadow-2xs space-y-2">
      <div className="flex items-center justify-between gap-2">
        <span className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[10px] font-bold uppercase ${b.color}`}>
          {b.icon}
          <span>{b.label}</span>
        </span>
        {resource.is_paid && !resource.is_unlocked ? (
          <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-100 text-amber-800 dark:bg-amber-950/70 dark:text-amber-300">
            <Lock className="w-3 h-3" />
            {resource.credit_cost ? `${resource.credit_cost} Credits` : "Premium"}
          </span>
        ) : (
          <span className="text-[10px] font-semibold text-slate-400">
            {resource.total_questions ? `${resource.total_questions} Qs` : resource.pages_count ? `${resource.pages_count} Pages` : resource.duration_minutes ? `${resource.duration_minutes} mins` : ""}
          </span>
        )}
      </div>

      <h4 className="text-xs sm:text-sm font-bold text-slate-900 dark:text-white leading-snug">
        {title}
      </h4>

      <div className="flex flex-wrap items-center gap-2 pt-1">
        {rt === "study_material" && (
          resource.is_unlocked !== false && resource.pdf_url ? (
            <>
              <a
                href={`${apiBase}${resource.pdf_url}${tokenParam}`}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-purple-600 hover:bg-purple-700 text-white text-[11px] font-bold transition-colors"
              >
                <Download className="w-3 h-3" />
                PDF
              </a>
              {resource.docx_url && (
                <a
                  href={`${apiBase}${resource.docx_url}&download=1${tokenParam}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-300 dark:border-slate-700 hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-700 dark:text-slate-200 text-[11px] font-bold transition-colors"
                >
                  <FileText className="w-3 h-3" />
                  Word DOCX
                </a>
              )}
              <Link
                href="/dashboard/study-material"
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-200 text-[11px] font-bold"
              >
                Read Library <ArrowRight className="w-3 h-3" />
              </Link>
            </>
          ) : (
            <Link
              href="/dashboard/study-material"
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-amber-500 hover:bg-amber-600 text-white text-[11px] font-bold"
            >
              <Lock className="w-3 h-3" />
              Unlock in Study Materials
            </Link>
          )
        )}

        {rt === "question_bank_set" && (
          <>
            <Link
              href={`/dashboard/student?tab=question-bank&set=${encodeURIComponent(resource.resource_id)}`}
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-indigo-600 hover:bg-indigo-700 text-white text-[11px] font-bold"
            >
              Practice Set <ArrowRight className="w-3 h-3" />
            </Link>
            {resource.pdf_url && (
              <a
                href={`${apiBase}${resource.pdf_url}&download=1${tokenParam}`}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-300 dark:border-slate-700 text-slate-700 dark:text-slate-200 text-[11px] font-bold"
              >
                <Download className="w-3 h-3" /> PDF
              </a>
            )}
            {resource.docx_url && (
              <a
                href={`${apiBase}${resource.docx_url}&download=1${tokenParam}`}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-slate-300 dark:border-slate-700 text-slate-700 dark:text-slate-200 text-[11px] font-bold"
              >
                <FileText className="w-3 h-3" /> Word DOCX
              </a>
            )}
          </>
        )}

        {rt === "mock_test" && (
          <Link
            href="/dashboard/student?tab=mock-tests"
            className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-[11px] font-bold"
          >
            {resource.is_unlocked === false ? "View / Unlock Mock Test" : "Open Mock Test"}
            <ArrowRight className="w-3 h-3" />
          </Link>
        )}

        {rt === "exam" && (
          <Link
            href={resource.exam_code ? `/exam/${encodeURIComponent(resource.exam_code)}` : "/dashboard/student?tab=assigned"}
            className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold"
          >
            View Assessment {resource.exam_code ? `(${resource.exam_code})` : ""}
            <ArrowRight className="w-3 h-3" />
          </Link>
        )}
      </div>
    </div>
  );
}
