export type TourRole = "teacher" | "student" | "admin";

export type TourStatus = "NOT_STARTED" | "IN_PROGRESS" | "COMPLETED" | "SKIPPED";

export type TourMode = "explanation" | "interactive";

export type TourPlacement = "auto" | "top" | "bottom" | "left" | "right";

export interface TourStep {
  stepId: string;
  targetSelector: string;
  /** Optional fallback selector if primary element is hidden on certain breakpoints */
  fallbackSelector?: string;
  /** Route path where this step lives (e.g. "/dashboard/teacher") */
  route: string;
  /** Optional dashboard query tab (e.g. "create", "bank", "exams") switched via ?tab= and switch-tab event */
  tab?: string;
  /** Whether the mobile sidebar drawer should open for this step (usually false to keep mobile UI unobstructed) */
  requiresMobileSidebar?: boolean;
  title: string;
  description: string;
  ctaText?: string;
  placement?: TourPlacement;
  /** Whether Interactive Mode allows clicking the real highlighted element to advance */
  interactiveAllowed?: boolean;
  interactiveHint?: string;
  nextStepCondition?: "manual" | "click_target";
  optionalSkip?: boolean;
}

export interface TourDefinition {
  tourId: string;
  role: TourRole;
  title: string;
  description: string;
  steps: TourStep[];
}

export interface PersistedTourRecord {
  userId: string;
  role: TourRole;
  tourId: string;
  currentStepIndex: number;
  currentStepId: string | null;
  completedSteps: string[];
  skippedSteps: string[];
  status: TourStatus;
  mode: TourMode;
  existingUserInvited?: boolean;
  lastUpdatedAt: string;
  completedAt: string | null;
}

export type PersistedOnboardingMap = Record<string, PersistedTourRecord>;
