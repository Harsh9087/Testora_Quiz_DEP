"use client";

import React, { useEffect, useState } from "react";
import {
  ArrowRight,
  CheckCircle2,
  Compass,
  Eye,
  GraduationCap,
  MousePointerClick,
  Play,
  RotateCcw,
  ShieldCheck,
  Sparkles,
  X,
} from "lucide-react";
import { TourDefinition, TourMode } from "@/lib/onboarding/types";

interface WelcomeModalProps {
  variant: "none" | "welcome" | "existing_invite" | "resume_prompt" | "completed";
  userName: string | null;
  tour: TourDefinition;
  currentStepIndex: number;
  defaultMode: TourMode;
  reducedMotion: boolean;
  onStartTour: (mode: TourMode) => void;
  onResumeTour: () => void;
  onRestartTour: (mode: TourMode) => void;
  onExploreMyself: () => void;
  onSkipForNow: () => void;
  onCloseCompleted: () => void;
}

export default function WelcomeModal({
  variant,
  userName,
  tour,
  currentStepIndex,
  defaultMode,
  reducedMotion,
  onStartTour,
  onResumeTour,
  onRestartTour,
  onExploreMyself,
  onSkipForNow,
  onCloseCompleted,
}: WelcomeModalProps) {
  const [selectedMode, setSelectedMode] = useState<TourMode>(defaultMode);

  useEffect(() => {
    setSelectedMode(defaultMode);
  }, [defaultMode]);

  useEffect(() => {
    if (variant === "none") return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        if (variant === "completed") onCloseCompleted();
        else onSkipForNow();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [variant, onCloseCompleted, onSkipForNow]);

  if (variant === "none") return null;

  const firstName = userName ? userName.trim().split(/\s+/)[0] : null;
  const roleLabel =
    tour.role === "student"
      ? "Student Portal"
      : tour.role === "admin"
      ? "Admin Console"
      : "Teacher Workspace";

  // Unobtrusive floating resume prompt when paused or refreshed mid-tour
  if (variant === "resume_prompt") {
    return (
      <div
        role="region"
        aria-label="Resume guided tour"
        className={`fixed bottom-4 left-4 right-4 sm:left-auto sm:right-5 sm:bottom-5 sm:w-[360px] z-[9980] bg-white dark:bg-[#111C31] border border-blue-200 dark:border-blue-800/70 rounded-2xl p-3.5 shadow-2xl flex items-center justify-between gap-3 ${
          reducedMotion ? "" : "animate-in fade-in slide-in-from-bottom-3 duration-200"
        }`}
      >
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-xl bg-[#EFF6FF] dark:bg-[#172B4D] text-[#2563EB] dark:text-[#60A5FA] flex items-center justify-center shrink-0">
            <Compass className="w-4.5 h-4.5" />
          </div>
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-[#111827] dark:text-[#F1F5F9] truncate">
              Resume Guided Tour
            </div>
            <div className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] truncate">
              Saved at Step {currentStepIndex + 1} of {tour.steps.length}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            onClick={onResumeTour}
            className="px-3 py-1.5 rounded-xl bg-[#2563EB] hover:bg-[#1D4ED8] text-white text-xs font-bold shadow-xs cursor-pointer transition-all flex items-center gap-1"
          >
            <Play className="w-3 h-3 fill-current" />
            <span>Resume</span>
          </button>
          <button
            type="button"
            onClick={onSkipForNow}
            className="p-1.5 rounded-lg text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
            title="Dismiss tour prompt"
            aria-label="Dismiss resume tour prompt"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>
    );
  }

  // Tour Completed Celebration Modal
  if (variant === "completed") {
    return (
      <div
        className="fixed inset-0 z-[9996] bg-slate-950/60 backdrop-blur-xs flex items-center justify-center p-4"
        role="dialog"
        aria-modal="true"
        aria-labelledby="tour-completed-title"
      >
        <div
          className={`w-full max-w-md bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-3xl p-6 sm:p-7 shadow-2xl text-center space-y-5 ${
            reducedMotion ? "" : "animate-in fade-in zoom-in-95 duration-200"
          }`}
        >
          <div className="w-16 h-16 rounded-2xl bg-emerald-50 dark:bg-emerald-950/50 border border-emerald-200 dark:border-emerald-800 text-emerald-600 dark:text-emerald-400 flex items-center justify-center mx-auto shadow-sm">
            <CheckCircle2 className="w-9 h-9" />
          </div>

          <div className="space-y-1.5">
            <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 dark:bg-emerald-950/70 text-emerald-800 dark:text-emerald-300">
              <Sparkles className="w-3 h-3" />
              <span>Tour Completed</span>
            </span>
            <h2
              id="tour-completed-title"
              className="text-xl font-extrabold text-[#111827] dark:text-[#F1F5F9]"
            >
              You&apos;re All Set{firstName ? `, ${firstName}` : ""}!
            </h2>
            <p className="text-xs sm:text-sm text-[#64748B] dark:text-[#A3B1C6] leading-relaxed">
              You have completed the <strong>{tour.title}</strong>. You can restart this interactive walkthrough anytime from the <strong>Guided Tour</strong> button or <strong>Help &amp; Settings</strong>.
            </p>
          </div>

          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 pt-1">
            <button
              type="button"
              onClick={() => onRestartTour(selectedMode)}
              className="flex-1 py-2.5 px-4 rounded-xl border border-[#E2E8F0] dark:border-[#263449] bg-[#F8FAFC] dark:bg-[#17243A] hover:bg-slate-100 dark:hover:bg-slate-800 text-xs font-bold text-[#111827] dark:text-[#F1F5F9] flex items-center justify-center gap-1.5 cursor-pointer transition-all"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>Restart Tour</span>
            </button>
            <button
              type="button"
              onClick={onCloseCompleted}
              className="flex-1 py-2.5 px-4 rounded-xl bg-[#2563EB] hover:bg-[#1D4ED8] text-white text-xs font-bold flex items-center justify-center gap-1.5 shadow-md shadow-blue-600/20 cursor-pointer transition-all"
            >
              <span>Go to {roleLabel}</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      </div>
    );
  }

  // First-Time Welcome Modal OR Existing-User One-Time Optional Invitation
  const isExistingInvite = variant === "existing_invite";

  return (
    <div
      className="fixed inset-0 z-[9996] bg-slate-950/60 backdrop-blur-xs flex items-center justify-center p-3 sm:p-4"
      role="dialog"
      aria-modal="true"
      aria-labelledby="testora-welcome-heading"
    >
      <div
        className={`w-full max-w-lg bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-3xl overflow-hidden shadow-2xl ${
          reducedMotion ? "" : "animate-in fade-in zoom-in-95 duration-200"
        }`}
      >
        {/* Top Navy Brand Header */}
        <div className="relative bg-gradient-to-r from-[#0F172A] via-[#1E3A8A] to-[#2563EB] px-5 sm:px-7 py-5 sm:py-6 text-white">
          <button
            type="button"
            onClick={onSkipForNow}
            className="absolute top-4 right-4 p-1.5 rounded-xl bg-white/10 hover:bg-white/20 text-white/80 hover:text-white transition-colors cursor-pointer"
            aria-label="Close welcome dialog"
            title="Skip for Now (Esc)"
          >
            <X className="w-4 h-4" />
          </button>

          <div className="flex items-start gap-3.5 pr-8">
            <div className="w-12 h-12 rounded-2xl bg-white/15 backdrop-blur-xs border border-white/25 flex items-center justify-center shrink-0 shadow-lg">
              {tour.role === "student" ? (
                <GraduationCap className="w-6 h-6 text-white" />
              ) : tour.role === "admin" ? (
                <ShieldCheck className="w-6 h-6 text-white" />
              ) : (
                <Sparkles className="w-6 h-6 text-amber-300" />
              )}
            </div>

            <div className="space-y-1">
              <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider bg-white/15 border border-white/20 text-blue-100">
                <span>{roleLabel}</span>
                <span>•</span>
                <span>{tour.steps.length} Quick Steps</span>
              </div>

              <h2
                id="testora-welcome-heading"
                className="text-lg sm:text-xl font-extrabold tracking-tight text-white"
              >
                {isExistingInvite
                  ? `Welcome Back${firstName ? `, ${firstName}` : ""}!`
                  : `Welcome to TestoraQuiz${firstName ? `, ${firstName}` : ""}!`}
              </h2>
            </div>
          </div>
        </div>

        {/* Body */}
        <div className="p-5 sm:p-7 space-y-5">
          <p className="text-xs sm:text-sm text-[#64748B] dark:text-[#A3B1C6] leading-relaxed">
            {isExistingInvite
              ? "We've added an interactive step-by-step guided tour to help you discover every tool in your workspace effortlessly. Would you like a quick walkthrough?"
              : "Your smarter assessment experience starts here. Let's take a quick tour and show you how everything works."}
          </p>

          {/* Tour Mode Selector */}
          <div className="space-y-2">
            <div className="text-[11px] font-bold uppercase tracking-wider text-slate-400 dark:text-slate-500">
              Choose Your Tour Style
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <button
                type="button"
                onClick={() => setSelectedMode("explanation")}
                className={`p-3 rounded-2xl border text-left transition-all cursor-pointer flex items-start gap-2.5 ${
                  selectedMode === "explanation"
                    ? "bg-[#EFF6FF] dark:bg-[#172B4D] border-[#2563EB] ring-1 ring-[#2563EB]/30"
                    : "bg-[#F8FAFC] dark:bg-[#0F172A] border-[#E2E8F0] dark:border-[#263449] hover:border-blue-300"
                }`}
              >
                <div className="w-8 h-8 rounded-xl bg-blue-600 text-white flex items-center justify-center shrink-0 mt-0.5">
                  <Eye className="w-4 h-4" />
                </div>
                <div>
                  <div className="text-xs font-extrabold text-[#111827] dark:text-[#F1F5F9]">
                    Guided Overview
                  </div>
                  <div className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] leading-snug mt-0.5">
                    Click Next to explore each feature safely.
                  </div>
                </div>
              </button>

              <button
                type="button"
                onClick={() => setSelectedMode("interactive")}
                className={`p-3 rounded-2xl border text-left transition-all cursor-pointer flex items-start gap-2.5 ${
                  selectedMode === "interactive"
                    ? "bg-emerald-50/80 dark:bg-emerald-950/40 border-emerald-500 ring-1 ring-emerald-500/30"
                    : "bg-[#F8FAFC] dark:bg-[#0F172A] border-[#E2E8F0] dark:border-[#263449] hover:border-emerald-400"
                }`}
              >
                <div className="w-8 h-8 rounded-xl bg-emerald-600 text-white flex items-center justify-center shrink-0 mt-0.5">
                  <MousePointerClick className="w-4 h-4" />
                </div>
                <div>
                  <div className="text-xs font-extrabold text-[#111827] dark:text-[#F1F5F9]">
                    Interactive Practice
                  </div>
                  <div className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] leading-snug mt-0.5">
                    Click real highlighted buttons to learn hands-on.
                  </div>
                </div>
              </button>
            </div>
          </div>

          {/* Primary & Secondary CTAs */}
          <div className="space-y-2.5 pt-1">
            <button
              type="button"
              onClick={() => onStartTour(selectedMode)}
              className="w-full py-3 px-4 rounded-xl bg-[#2563EB] hover:bg-[#1D4ED8] text-white text-xs sm:text-sm font-bold flex items-center justify-center gap-2 shadow-lg shadow-blue-600/25 active:scale-[0.99] transition-all cursor-pointer"
            >
              <Play className="w-4 h-4 fill-current" />
              <span>Start Guided Tour</span>
              <ArrowRight className="w-4 h-4" />
            </button>

            <div className="grid grid-cols-2 gap-2.5">
              <button
                type="button"
                onClick={onExploreMyself}
                className="py-2.5 px-3 rounded-xl border border-[#E2E8F0] dark:border-[#263449] bg-[#F8FAFC] dark:bg-[#17243A] hover:bg-slate-100 dark:hover:bg-slate-800 text-xs font-bold text-[#111827] dark:text-[#F1F5F9] cursor-pointer transition-all"
              >
                Explore Myself
              </button>

              <button
                type="button"
                onClick={onSkipForNow}
                className="py-2.5 px-3 rounded-xl border border-transparent hover:bg-slate-100 dark:hover:bg-slate-800/60 text-xs font-semibold text-[#64748B] dark:text-[#A3B1C6] cursor-pointer transition-all"
              >
                Skip for Now
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
