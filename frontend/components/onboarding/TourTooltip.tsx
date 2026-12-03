"use client";

import React, { useLayoutEffect, useRef, useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  CheckCircle2,
  MousePointerClick,
  Pause,
  SkipForward,
  Sparkles,
  X,
  AlertTriangle,
  Eye,
} from "lucide-react";
import { TourMode, TourStep } from "@/lib/onboarding/types";
import { TargetRect } from "./SpotlightOverlay";
import AnimatedPointer, { TooltipBox } from "./AnimatedPointer";

interface TourTooltipProps {
  step: TourStep;
  stepIndex: number;
  totalSteps: number;
  targetRect: TargetRect | null;
  targetMissing: boolean;
  mode: TourMode;
  reducedMotion: boolean;
  onNext: () => void;
  onPrev: () => void;
  onSkipStep: () => void;
  onSkipTour: () => void;
  onPauseTour: () => void;
  onChangeMode: (mode: TourMode) => void;
}

export default function TourTooltip({
  step,
  stepIndex,
  totalSteps,
  targetRect,
  targetMissing,
  mode,
  reducedMotion,
  onNext,
  onPrev,
  onSkipStep,
  onSkipTour,
  onPauseTour,
  onChangeMode,
}: TourTooltipProps) {
  const cardRef = useRef<HTMLDivElement | null>(null);
  const [tooltipBox, setTooltipBox] = useState<TooltipBox | null>(null);
  const [isMobile, setIsMobile] = useState(false);

  const isLastStep = stepIndex >= totalSteps - 1;
  const isInteractiveStep = mode === "interactive" && step.interactiveAllowed;
  const progressPct = Math.round(((stepIndex + 1) / Math.max(1, totalSteps)) * 100);

  useLayoutEffect(() => {
    const computePosition = () => {
      if (typeof window === "undefined") return;
      const vw = window.innerWidth;
      const vh = window.innerHeight;
      const mobile = vw < 768;
      setIsMobile(mobile);

      const cardEl = cardRef.current;
      const measuredW = cardEl ? cardEl.offsetWidth : mobile ? Math.min(vw - 24, 420) : 360;
      const measuredH = cardEl ? cardEl.offsetHeight : 260;

      if (mobile) {
        // Adaptive Bottom Sheet / Top Sheet on Mobile:
        // Never cover the highlighted button!
        const gap = 12;
        const sheetWidth = vw - 24;
        if (targetRect && targetRect.bottom > vh * 0.56) {
          // Target is in the lower half of the screen -> anchor sheet at top cleanly
          const top = 12;
          setTooltipBox({
            top,
            left: 12,
            width: sheetWidth,
            height: measuredH,
            placement: "top-sheet",
          });
        } else {
          // Target is in upper half (or missing) -> anchor bottom sheet above bottom edge
          const top = Math.max(gap, vh - measuredH - 12);
          setTooltipBox({
            top,
            left: 12,
            width: sheetWidth,
            height: measuredH,
            placement: "bottom-sheet",
          });
        }
        return;
      }

      // Desktop floating card placement
      const cardW = Math.min(370, vw - 32);
      const cardH = measuredH || 250;
      const gap = 24;

      if (!targetRect) {
        setTooltipBox({
          top: Math.max(20, (vh - cardH) / 2),
          left: Math.max(16, (vw - cardW) / 2),
          width: cardW,
          height: cardH,
          placement: "bottom",
        });
        return;
      }

      const spaceTop = targetRect.top;
      const spaceBottom = vh - targetRect.bottom;
      const spaceRight = vw - targetRect.right;
      const spaceLeft = targetRect.left;

      const preferred = step.placement && step.placement !== "auto" ? step.placement : "bottom";

      let chosen: "top" | "bottom" | "left" | "right" = "bottom";

      const fitsBottom = spaceBottom >= cardH + gap + 12;
      const fitsTop = spaceTop >= cardH + gap + 12;
      const fitsRight = spaceRight >= cardW + gap + 12;
      const fitsLeft = spaceLeft >= cardW + gap + 12;

      if (preferred === "bottom" && fitsBottom) chosen = "bottom";
      else if (preferred === "top" && fitsTop) chosen = "top";
      else if (preferred === "right" && fitsRight) chosen = "right";
      else if (preferred === "left" && fitsLeft) chosen = "left";
      else if (fitsBottom) chosen = "bottom";
      else if (fitsTop) chosen = "top";
      else if (fitsRight) chosen = "right";
      else if (fitsLeft) chosen = "left";
      else {
        chosen = spaceBottom >= spaceTop ? "bottom" : "top";
      }

      let top = 20;
      let left = 20;

      if (chosen === "bottom") {
        top = targetRect.bottom + gap;
        left = targetRect.left + targetRect.width / 2 - cardW / 2;
      } else if (chosen === "top") {
        top = targetRect.top - cardH - gap;
        left = targetRect.left + targetRect.width / 2 - cardW / 2;
      } else if (chosen === "right") {
        left = targetRect.right + gap;
        top = targetRect.top + targetRect.height / 2 - cardH / 2;
      } else if (chosen === "left") {
        left = targetRect.left - cardW - gap;
        top = targetRect.top + targetRect.height / 2 - cardH / 2;
      }

      // Clamp within viewport with safe margin
      left = Math.max(16, Math.min(left, vw - cardW - 16));
      top = Math.max(16, Math.min(top, vh - cardH - 16));

      setTooltipBox({
        top,
        left,
        width: cardW,
        height: cardH,
        placement: chosen,
      });
    };

    computePosition();
    const timer = setTimeout(computePosition, 40);
    return () => clearTimeout(timer);
  }, [targetRect, step.stepId, step.placement, targetMissing, mode]);

  return (
    <>
      <AnimatedPointer
        targetRect={targetMissing ? null : targetRect}
        tooltipBox={tooltipBox}
        reducedMotion={reducedMotion}
      />

      <div
        ref={cardRef}
        role="dialog"
        aria-modal="false"
        aria-labelledby="testora-tour-title"
        aria-describedby="testora-tour-desc"
        style={
          tooltipBox
            ? {
                position: "fixed",
                top: tooltipBox.top,
                left: tooltipBox.left,
                width: isMobile ? undefined : tooltipBox.width,
                right: isMobile ? 12 : undefined,
              }
            : {
                position: "fixed",
                bottom: 16,
                left: 16,
                width: 350,
              }
        }
        className={`z-[9995] bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-[0_20px_50px_rgba(15,23,42,0.28)] dark:shadow-[0_20px_50px_rgba(0,0,0,0.6)] p-4 sm:p-5 text-[#111827] dark:text-[#F1F5F9] max-h-[80dvh] overflow-y-auto ${
          reducedMotion ? "" : "transition-all duration-200 animate-in fade-in zoom-in-95"
        }`}
      >
        {/* Top Row: Step Counter + Mode Toggle + Pause/Close */}
        <div className="flex items-center justify-between gap-2 pb-2.5 border-b border-slate-100 dark:border-slate-800">
          <div className="flex items-center gap-2">
            <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-[#EFF6FF] text-[#1E3A8A] dark:bg-[#172B4D] dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-800/60">
              <Sparkles className="w-3 h-3 text-[#2563EB] dark:text-[#60A5FA]" />
              <span>
                Step {stepIndex + 1} of {totalSteps}
              </span>
            </span>

            {step.interactiveAllowed && (
              <button
                type="button"
                onClick={() =>
                  onChangeMode(mode === "interactive" ? "explanation" : "interactive")
                }
                className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold border transition-colors cursor-pointer ${
                  mode === "interactive"
                    ? "bg-emerald-50 dark:bg-emerald-950/50 text-emerald-700 dark:text-emerald-300 border-emerald-200 dark:border-emerald-800"
                    : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 border-slate-200 dark:border-slate-700 hover:border-blue-400"
                }`}
                title="Switch between Guided Explanation and Interactive Practice mode"
              >
                {mode === "interactive" ? (
                  <>
                    <MousePointerClick className="w-3 h-3" />
                    <span>Interactive</span>
                  </>
                ) : (
                  <>
                    <Eye className="w-3 h-3" />
                    <span>Explain Mode</span>
                  </>
                )}
              </button>
            )}
          </div>

          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={onPauseTour}
              className="p-1.5 rounded-lg text-slate-400 hover:text-blue-600 dark:hover:text-blue-400 hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
              title="Pause and Resume Later"
              aria-label="Pause tour and resume later"
            >
              <Pause className="w-3.5 h-3.5" />
            </button>
            <button
              type="button"
              onClick={onSkipTour}
              className="p-1.5 rounded-lg text-slate-400 hover:text-rose-600 dark:hover:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-950/40 transition-colors cursor-pointer"
              title="Exit Tour (Esc)"
              aria-label="Close guided tour"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Step Progress Bar */}
        <div className="w-full h-1 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden mt-2.5">
          <div
            className="h-full bg-gradient-to-r from-[#2563EB] to-[#3B82F6] rounded-full transition-all duration-300"
            style={{ width: `${progressPct}%` }}
          />
        </div>

        {/* Title & Explanation Body */}
        <div className="mt-3 space-y-2">
          <h3
            id="testora-tour-title"
            className="text-sm sm:text-base font-extrabold text-[#111827] dark:text-[#F1F5F9] leading-snug"
          >
            {step.title}
          </h3>
          <p
            id="testora-tour-desc"
            className="text-xs sm:text-[13px] text-[#64748B] dark:text-[#A3B1C6] leading-relaxed"
          >
            {step.description}
          </p>

          {step.ctaText && (
            <div className="flex items-center gap-1.5 text-[11px] font-bold text-[#2563EB] dark:text-[#60A5FA] bg-[#EFF6FF] dark:bg-[#172B4D] border border-blue-200/70 dark:border-blue-800/60 px-2.5 py-1.5 rounded-xl">
              <MousePointerClick className="w-3.5 h-3.5 shrink-0" />
              <span>{step.ctaText}</span>
            </div>
          )}

          {isInteractiveStep && !targetMissing && (
            <div className="flex items-center gap-2 text-[11px] font-semibold text-emerald-700 dark:text-emerald-300 bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800/60 px-2.5 py-1.5 rounded-xl">
              <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse shrink-0" />
              <span>
                {step.interactiveHint ||
                  "Click the highlighted element directly, or press Next to continue."}
              </span>
            </div>
          )}

          {targetMissing && (
            <div className="flex items-start gap-2 text-[11px] text-amber-800 dark:text-amber-300 bg-amber-50 dark:bg-amber-950/40 border border-amber-200 dark:border-amber-800/60 px-2.5 py-2 rounded-xl">
              <AlertTriangle className="w-3.5 h-3.5 shrink-0 mt-0.5 text-amber-600 dark:text-amber-400" />
              <span>
                This interface section is currently minimized or unavailable in this view. You can click <b>Skip Step</b> or <b>Next</b> to keep going.
              </span>
            </div>
          )}
        </div>

        {/* Action Controls Footer */}
        <div className="mt-4 pt-3 border-t border-slate-100 dark:border-slate-800 flex items-center justify-between gap-2 flex-wrap">
          <div className="flex items-center gap-1.5">
            <button
              type="button"
              onClick={onPrev}
              disabled={stepIndex === 0}
              className="inline-flex items-center gap-1 px-3 py-2 rounded-xl text-xs font-bold border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800/70 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer transition-all min-h-[36px]"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              <span>Previous</span>
            </button>

            {targetMissing && !isLastStep && (
              <button
                type="button"
                onClick={onSkipStep}
                className="inline-flex items-center gap-1 px-2.5 py-2 rounded-xl text-xs font-semibold text-amber-700 dark:text-amber-300 bg-amber-50 dark:bg-amber-950/40 border border-amber-200 dark:border-amber-800 hover:bg-amber-100 cursor-pointer transition-all min-h-[36px]"
              >
                <SkipForward className="w-3.5 h-3.5" />
                <span>Skip Step</span>
              </button>
            )}
          </div>

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={onSkipTour}
              className="px-2.5 py-2 rounded-xl text-xs font-semibold text-slate-500 dark:text-slate-400 hover:text-slate-800 dark:hover:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800/60 transition-colors cursor-pointer min-h-[36px]"
            >
              Skip Tour
            </button>

            <button
              type="button"
              onClick={onNext}
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold bg-[#2563EB] hover:bg-[#1D4ED8] text-white shadow-md shadow-blue-600/20 active:scale-[0.98] transition-all cursor-pointer min-h-[36px]"
            >
              {isLastStep ? (
                <>
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  <span>Finish Tour</span>
                </>
              ) : (
                <>
                  <span>Next</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </>
              )}
            </button>
          </div>
        </div>
      </div>
    </>
  );
}
