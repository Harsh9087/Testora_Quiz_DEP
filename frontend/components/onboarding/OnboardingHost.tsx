"use client";

import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { useAuthStore } from "@/store/authStore";
import { usePreferenceStore } from "@/store/preferenceStore";
import { useOnboardingStore } from "@/store/onboardingStore";
import { getTourByRole, resolveTourRole } from "@/lib/onboarding/tours";
import { TourStep } from "@/lib/onboarding/types";
import SpotlightOverlay, { TargetRect } from "./SpotlightOverlay";
import TourTooltip from "./TourTooltip";
import WelcomeModal from "./WelcomeModal";

function isElementVisible(el: HTMLElement | null): el is HTMLElement {
  if (!el) return false;
  const style = window.getComputedStyle(el);
  if (style.display === "none" || style.visibility === "hidden" || style.opacity === "0") {
    return false;
  }
  const rect = el.getBoundingClientRect();
  return rect.width > 0 && rect.height > 0;
}

function findVisibleTarget(step: TourStep): HTMLElement | null {
  if (typeof document === "undefined") return null;
  const primaryList = document.querySelectorAll<HTMLElement>(step.targetSelector);
  for (const candidate of primaryList) {
    if (isElementVisible(candidate)) return candidate;
  }
  if (step.fallbackSelector) {
    const fallbackList = document.querySelectorAll<HTMLElement>(step.fallbackSelector);
    for (const candidate of fallbackList) {
      if (isElementVisible(candidate)) return candidate;
    }
  }
  return null;
}

export default function OnboardingHost() {
  const pathname = usePathname();
  const router = useRouter();
  const { token, role, fullName } = useAuthStore();
  const reducedMotionPref = usePreferenceStore((s) => s.reduced_motion);

  const {
    userName,
    activeRole,
    isHydrated,
    welcomeModalMode,
    isTourActive,
    currentStepIndex,
    tourMode,
    missingTargetStepId,
    hydrateForUser,
    resetOnLogout,
    dismissWelcomeModal,
    startTour,
    resumeTour,
    restartTour,
    nextStep,
    prevStep,
    skipCurrentStep,
    skipTour,
    pauseTour,
    setTourMode,
    setMissingTargetStepId,
    closeCompletedModal,
  } = useOnboardingStore();

  const [systemReducedMotion, setSystemReducedMotion] = useState(false);
  const [targetRect, setTargetRect] = useState<TargetRect | null>(null);
  const activeElementRef = useRef<HTMLElement | null>(null);
  const pollTimerRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const reducedMotion = reducedMotionPref || systemReducedMotion;

  // Protected route check (never interrupt live exams, instructions, forms, or auth)
  const isProtectedRoute =
    !pathname ||
    pathname.startsWith("/exam") ||
    pathname.startsWith("/forms") ||
    pathname.startsWith("/custom-forms") ||
    pathname.startsWith("/login") ||
    pathname.startsWith("/register");

  const resolvedRole = useMemo(
    () => activeRole || resolveTourRole(role, pathname),
    [activeRole, role, pathname]
  );
  const tour = useMemo(() => getTourByRole(resolvedRole), [resolvedRole]);
  const currentStep = tour.steps[currentStepIndex] || null;

  // Detect OS reduced motion preference
  useEffect(() => {
    if (typeof window === "undefined") return;
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    setSystemReducedMotion(mq.matches);
    const onChange = (e: MediaQueryListEvent) => setSystemReducedMotion(e.matches);
    mq.addEventListener("change", onChange);
    return () => mq.removeEventListener("change", onChange);
  }, []);

  // Hydrate or reset onboarding state when token / role changes
  useEffect(() => {
    const activeToken =
      token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) {
      resetOnLogout();
      return;
    }
    const targetRole = resolveTourRole(role, pathname);
    hydrateForUser({ token: activeToken, role: targetRole, pathname });
  }, [token, role, pathname, hydrateForUser, resetOnLogout]);

  const measureCurrentTarget = useCallback(() => {
    if (!currentStep || !isTourActive) return;
    const el = findVisibleTarget(currentStep);
    if (el) {
      activeElementRef.current = el;
      const r = el.getBoundingClientRect();
      setTargetRect({
        top: r.top,
        left: r.left,
        width: r.width,
        height: r.height,
        right: r.right,
        bottom: r.bottom,
      });
      if (missingTargetStepId) setMissingTargetStepId(null);
    }
  }, [currentStep, isTourActive, missingTargetStepId, setMissingTargetStepId]);

  // Route-aware & Tab-aware step synchronization + Target waiting
  useEffect(() => {
    if (pollTimerRef.current) {
      clearInterval(pollTimerRef.current);
      pollTimerRef.current = null;
    }

    if (!isTourActive || !currentStep || isProtectedRoute) {
      setTargetRect(null);
      activeElementRef.current = null;
      return;
    }

    // Close mobile sidebar drawer automatically unless step specifically targets inside drawer
    if (typeof window !== "undefined" && !currentStep.requiresMobileSidebar) {
      window.dispatchEvent(new CustomEvent("close-sidebar-menu"));
    }

    // 1. Navigate to step's route if we are on a different pathname
    const cleanCurrentPath = (pathname || "").replace(/\/$/, "");
    const cleanTargetRoute = currentStep.route.replace(/\/$/, "");
    const targetUrl = currentStep.tab
      ? `${cleanTargetRoute}?tab=${encodeURIComponent(currentStep.tab)}`
      : cleanTargetRoute;

    if (cleanCurrentPath !== cleanTargetRoute) {
      router.push(targetUrl);
    } else if (currentStep.tab && typeof window !== "undefined") {
      // Same dashboard route -> ensure matching tab is active cleanly
      const params = new URLSearchParams(window.location.search);
      const existingTab = params.get("tab");
      const desiredTab = currentStep.tab;
      const isDefaultOverview =
        (desiredTab === "overview" || desiredTab === "assigned") && !existingTab;

      if (existingTab !== desiredTab && !isDefaultOverview) {
        const nextUrl =
          desiredTab === "overview" || desiredTab === "assigned"
            ? cleanTargetRoute
            : `${cleanTargetRoute}?tab=${desiredTab}`;
        window.history.pushState(null, "", nextUrl);
        window.dispatchEvent(new CustomEvent("switch-tab", { detail: desiredTab }));
      } else {
        // Also emit switch-tab to ensure internal React state reflects URL
        window.dispatchEvent(new CustomEvent("switch-tab", { detail: desiredTab }));
      }
    }

    // 2. Poll briefly until destination element renders & becomes visible
    let attempts = 0;
    const maxAttempts = 28; // ~2.8 seconds

    const tryLocate = () => {
      attempts += 1;
      const el = findVisibleTarget(currentStep);
      if (el) {
        if (pollTimerRef.current) {
          clearInterval(pollTimerRef.current);
          pollTimerRef.current = null;
        }
        activeElementRef.current = el;
        try {
          el.scrollIntoView({
            behavior: reducedMotion ? "auto" : "smooth",
            block: "center",
            inline: "nearest",
          });
        } catch {}

        // Re-measure after smooth scroll settles
        setTimeout(() => measureCurrentTarget(), reducedMotion ? 20 : 280);
        measureCurrentTarget();
      } else if (attempts >= maxAttempts) {
        if (pollTimerRef.current) {
          clearInterval(pollTimerRef.current);
          pollTimerRef.current = null;
        }
        setTargetRect(null);
        setMissingTargetStepId(currentStep.stepId);
        console.warn(
          `[Onboarding] Target element not found for step '${currentStep.stepId}' (${currentStep.targetSelector}). Offering Skip Step fallback.`
        );
      }
    };

    tryLocate();
    pollTimerRef.current = setInterval(tryLocate, 100);

    return () => {
      if (pollTimerRef.current) {
        clearInterval(pollTimerRef.current);
        pollTimerRef.current = null;
      }
    };
  }, [
    isTourActive,
    currentStep,
    pathname,
    router,
    isProtectedRoute,
    reducedMotion,
    measureCurrentTarget,
    setMissingTargetStepId,
  ]);

  // Keep highlight & arrow synced on scroll (capture phase captures <main> overflow scroll!), resize & orientation change
  useEffect(() => {
    if (!isTourActive) return;

    const handleReposition = () => measureCurrentTarget();
    window.addEventListener("scroll", handleReposition, true);
    window.addEventListener("resize", handleReposition);
    window.addEventListener("orientationchange", handleReposition);

    let ro: ResizeObserver | null = null;
    if (typeof ResizeObserver !== "undefined" && activeElementRef.current) {
      ro = new ResizeObserver(handleReposition);
      ro.observe(activeElementRef.current);
    }

    return () => {
      window.removeEventListener("scroll", handleReposition, true);
      window.removeEventListener("resize", handleReposition);
      window.removeEventListener("orientationchange", handleReposition);
      if (ro) ro.disconnect();
    };
  }, [isTourActive, currentStepIndex, measureCurrentTarget]);

  // Interactive Practice Mode: safely advance when user clicks the real highlighted target
  useEffect(() => {
    if (
      !isTourActive ||
      !currentStep ||
      tourMode !== "interactive" ||
      !currentStep.interactiveAllowed
    ) {
      return;
    }

    const handleTargetClick = (e: MouseEvent) => {
      const targetEl = activeElementRef.current || findVisibleTarget(currentStep);
      if (!targetEl) return;
      if (targetEl === e.target || targetEl.contains(e.target as Node)) {
        // Allow native app navigation to happen normally, then advance to the next step
        setTimeout(() => {
          nextStep();
        }, 220);
      }
    };

    document.addEventListener("click", handleTargetClick, true);
    return () => document.removeEventListener("click", handleTargetClick, true);
  }, [isTourActive, currentStep, tourMode, nextStep]);

  // Keyboard Accessibility (Escape / Left / Right)
  useEffect(() => {
    if (!isTourActive) return;
    const handleKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        e.preventDefault();
        pauseTour();
      } else if (e.key === "ArrowRight") {
        nextStep();
      } else if (e.key === "ArrowLeft") {
        prevStep();
      }
    };
    window.addEventListener("keydown", handleKey);
    return () => window.removeEventListener("keydown", handleKey);
  }, [isTourActive, pauseTour, nextStep, prevStep]);

  if (isProtectedRoute || !isHydrated) return null;

  const effectiveName = userName || fullName || null;

  return (
    <>
      <WelcomeModal
        variant={isTourActive ? "none" : welcomeModalMode}
        userName={effectiveName}
        tour={tour}
        currentStepIndex={currentStepIndex}
        defaultMode={tourMode}
        reducedMotion={reducedMotion}
        onStartTour={(mode) => startTour(mode, 0)}
        onResumeTour={() => resumeTour()}
        onRestartTour={(mode) => restartTour(mode)}
        onExploreMyself={() => dismissWelcomeModal("explore")}
        onSkipForNow={() => dismissWelcomeModal("skip")}
        onCloseCompleted={() => {
          closeCompletedModal();
          const portalHomeRoute =
            tour.role === "student"
              ? "/dashboard/student"
              : tour.role === "admin"
              ? "/admin"
              : "/dashboard/teacher";
          const cleanCurrentPath = (pathname || "").replace(/\/$/, "");
          if (cleanCurrentPath !== portalHomeRoute) {
            router.push(portalHomeRoute);
          } else if (typeof window !== "undefined") {
            const defaultTab = tour.role === "student" ? "assigned" : tour.role === "teacher" ? "overview" : "";
            if (window.location.search) {
              router.push(portalHomeRoute);
            }
            if (defaultTab) {
              window.dispatchEvent(new CustomEvent("switch-tab", { detail: defaultTab }));
            }
          }
        }}
      />

      {isTourActive && currentStep && (
        <>
          <SpotlightOverlay
            targetRect={missingTargetStepId === currentStep.stepId ? null : targetRect}
            allowTargetClick={
              tourMode === "interactive" && Boolean(currentStep.interactiveAllowed)
            }
            reducedMotion={reducedMotion}
            onBackdropClick={() => pauseTour()}
          />

          <TourTooltip
            step={currentStep}
            stepIndex={currentStepIndex}
            totalSteps={tour.steps.length}
            targetRect={targetRect}
            targetMissing={missingTargetStepId === currentStep.stepId}
            mode={tourMode}
            reducedMotion={reducedMotion}
            onNext={() => nextStep()}
            onPrev={() => prevStep()}
            onSkipStep={() => skipCurrentStep()}
            onSkipTour={() => skipTour()}
            onPauseTour={() => pauseTour()}
            onChangeMode={(m) => setTourMode(m)}
          />
        </>
      )}
    </>
  );
}
