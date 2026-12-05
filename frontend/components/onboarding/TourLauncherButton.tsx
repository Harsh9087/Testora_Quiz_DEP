"use client";

import React, { useState, useRef, useEffect } from "react";
import Link from "next/link";
import {
  Compass,
  Eye,
  HelpCircle,
  MousePointerClick,
  Play,
  RotateCcw,
  ChevronDown,
  ExternalLink,
} from "lucide-react";
import { usePathname } from "next/navigation";
import { useAuthStore } from "@/store/authStore";
import { useOnboardingStore } from "@/store/onboardingStore";
import { getTourByRole, resolveTourRole } from "@/lib/onboarding/tours";

interface TourLauncherButtonProps {
  variant?: "header" | "card";
}

export default function TourLauncherButton({ variant = "header" }: TourLauncherButtonProps) {
  const pathname = usePathname();
  const { role } = useAuthStore();
  const {
    recordsByTourId,
    startTour,
    resumeTour,
    restartTour,
  } = useOnboardingStore();

  const [menuOpen, setMenuOpen] = useState(false);
  const containerRef = useRef<HTMLDivElement | null>(null);

  const resolvedRole = resolveTourRole(role, pathname);
  const tour = getTourByRole(resolvedRole);
  const record = recordsByTourId[tour.tourId];
  const isInProgress = record?.status === "IN_PROGRESS";
  const isCompleted = record?.status === "COMPLETED";

  useEffect(() => {
    if (!menuOpen) return;
    const handleOutside = (e: Event) => {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setMenuOpen(false);
      }
    };
    const handleEsc = (e: KeyboardEvent) => {
      if (e.key === "Escape") setMenuOpen(false);
    };
    document.addEventListener("pointerdown", handleOutside, true);
    document.addEventListener("touchstart", handleOutside, true);
    document.addEventListener("keydown", handleEsc);
    return () => {
      document.removeEventListener("pointerdown", handleOutside, true);
      document.removeEventListener("touchstart", handleOutside, true);
      document.removeEventListener("keydown", handleEsc);
    };
  }, [menuOpen]);

  if (variant === "card") {
    return (
      <div className="p-4 sm:p-5 rounded-2xl bg-gradient-to-br from-[#EFF6FF] to-white dark:from-[#172B4D]/60 dark:to-[#17243A] border border-blue-200/80 dark:border-blue-800/60 space-y-3">
        <div className="flex items-start justify-between gap-3">
          <div className="flex items-start gap-3">
            <div className="w-10 h-10 rounded-xl bg-[#2563EB] text-white flex items-center justify-center shrink-0 shadow-sm">
              <Compass className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-xs sm:text-sm font-extrabold text-[#111827] dark:text-[#F1F5F9]">
                Interactive Platform Tour ({tour.title})
              </h3>
              <p className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] mt-0.5">
                {isCompleted
                  ? "Tour completed. Replay anytime in Guided Overview or Interactive Practice mode."
                  : isInProgress
                  ? `Paused at Step ${(record?.currentStepIndex ?? 0) + 1} of ${tour.steps.length}.`
                  : "Learn how every TestoraQuiz feature works with step-by-step highlights and animated pointers."}
              </p>
            </div>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2 pt-1">
          {isInProgress && (
            <button
              type="button"
              onClick={() => resumeTour()}
              className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold cursor-pointer transition-all shadow-xs"
            >
              <Play className="w-3.5 h-3.5 fill-current" />
              <span>Resume Tour (Step {(record?.currentStepIndex ?? 0) + 1})</span>
            </button>
          )}

          <button
            type="button"
            onClick={() => restartTour("explanation")}
            className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[#2563EB] hover:bg-[#1D4ED8] text-white text-xs font-bold cursor-pointer transition-all shadow-xs"
          >
            {isCompleted || isInProgress ? (
              <RotateCcw className="w-3.5 h-3.5" />
            ) : (
              <Play className="w-3.5 h-3.5 fill-current" />
            )}
            <span>{isCompleted || isInProgress ? "Restart Guided Tour" : "Start Platform Tour"}</span>
          </button>

          <button
            type="button"
            onClick={() => restartTour("interactive")}
            className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] hover:border-[#2563EB] text-xs font-bold text-[#111827] dark:text-[#F1F5F9] cursor-pointer transition-all"
          >
            <MousePointerClick className="w-3.5 h-3.5 text-emerald-600" />
            <span>Interactive Practice Mode</span>
          </button>
        </div>
      </div>
    );
  }

  return (
    <div ref={containerRef} className="relative" data-tour="tour-launcher-btn">
      <button
        type="button"
        onClick={() => setMenuOpen((prev) => !prev)}
        className="inline-flex items-center justify-center gap-1.5 h-8 w-8 md:h-9 md:w-auto md:px-2.5 rounded-lg sm:rounded-xl bg-[#EFF6FF] hover:bg-blue-100 dark:bg-[#172B4D] dark:hover:bg-blue-900/50 text-[#2563EB] dark:text-[#60A5FA] border border-blue-200/70 dark:border-blue-800/60 text-xs font-bold transition-all cursor-pointer shadow-2xs shrink-0"
        title="Platform Guided Tour & Help"
        aria-expanded={menuOpen}
        aria-haspopup="menu"
      >
        <Compass className="w-3.5 h-3.5 shrink-0" />
        <span className="hidden md:inline">Tour</span>
        <ChevronDown className="w-3 h-3 hidden md:inline opacity-70" />
      </button>

      {menuOpen && (
        <div
          role="menu"
          className="fixed sm:absolute right-3 sm:right-0 top-14 sm:top-full sm:mt-2 w-64 bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-2xl p-2 z-50 space-y-1 animate-in fade-in zoom-in-95 duration-150"
        >
          <div className="px-2.5 py-1.5 border-b border-slate-100 dark:border-slate-800">
            <div className="text-[11px] font-extrabold text-[#111827] dark:text-[#F1F5F9]">
              Guided Onboarding &amp; Help
            </div>
            <div className="text-[10px] text-[#64748B] dark:text-[#A3B1C6]">
              {tour.title}
            </div>
          </div>

          {isInProgress && (
            <button
              type="button"
              role="menuitem"
              onClick={() => {
                setMenuOpen(false);
                resumeTour();
              }}
              className="w-full px-2.5 py-2 rounded-xl text-left text-xs font-bold text-emerald-700 dark:text-emerald-300 bg-emerald-50/70 dark:bg-emerald-950/40 hover:bg-emerald-100 dark:hover:bg-emerald-900/50 flex items-center gap-2 cursor-pointer transition-colors"
            >
              <Play className="w-3.5 h-3.5 fill-current shrink-0" />
              <span>Resume Tour (Step {(record?.currentStepIndex ?? 0) + 1}/{tour.steps.length})</span>
            </button>
          )}

          <button
            type="button"
            role="menuitem"
            onClick={() => {
              setMenuOpen(false);
              if (isCompleted || isInProgress) {
                restartTour("explanation");
              } else {
                startTour("explanation", 0);
              }
            }}
            className="w-full px-2.5 py-2 rounded-xl text-left text-xs font-semibold text-[#111827] dark:text-[#F1F5F9] hover:bg-[#EFF6FF] dark:hover:bg-[#172B4D] hover:text-[#2563EB] dark:hover:text-[#60A5FA] flex items-center gap-2 cursor-pointer transition-colors"
          >
            {isCompleted || isInProgress ? (
              <RotateCcw className="w-3.5 h-3.5 text-[#2563EB] shrink-0" />
            ) : (
              <Eye className="w-3.5 h-3.5 text-[#2563EB] shrink-0" />
            )}
            <span>
              {isCompleted || isInProgress ? "Restart My Guided Tour" : "Start Platform Tour"}
            </span>
          </button>

          <button
            type="button"
            role="menuitem"
            onClick={() => {
              setMenuOpen(false);
              restartTour("interactive");
            }}
            className="w-full px-2.5 py-2 rounded-xl text-left text-xs font-semibold text-[#111827] dark:text-[#F1F5F9] hover:bg-emerald-50 dark:hover:bg-emerald-950/40 hover:text-emerald-700 dark:hover:text-emerald-300 flex items-center gap-2 cursor-pointer transition-colors"
          >
            <MousePointerClick className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
            <span>Interactive Practice Tour</span>
          </button>

          {resolvedRole !== "admin" && (
            <Link
              href="/dashboard/support"
              role="menuitem"
              onClick={() => setMenuOpen(false)}
              className="w-full px-2.5 py-2 rounded-xl text-left text-xs font-semibold text-[#64748B] dark:text-[#A3B1C6] hover:bg-slate-100 dark:hover:bg-slate-800 hover:text-[#111827] dark:hover:text-white flex items-center justify-between transition-colors"
            >
              <span className="flex items-center gap-2">
                <HelpCircle className="w-3.5 h-3.5 shrink-0" />
                <span>Feature Help &amp; Support</span>
              </span>
              <ExternalLink className="w-3 h-3 opacity-60" />
            </Link>
          )}
        </div>
      )}
    </div>
  );
}
