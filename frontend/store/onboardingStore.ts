import { create } from "zustand";
import { apiFetch } from "@/lib/api";
import { parseUtcDate } from "@/lib/dateUtils";
import {
  PersistedOnboardingMap,
  PersistedTourRecord,
  TourDefinition,
  TourMode,
  TourRole,
  TourStatus,
} from "@/lib/onboarding/types";
import { getTourByRole } from "@/lib/onboarding/tours";

const LOCAL_STORAGE_PREFIX = "testora_onboarding_v1";
const JUST_REGISTERED_SESSION_KEY = "testora_just_registered";

// Accounts created within the last 15 minutes with NOT_STARTED status are treated as new users
const NEW_ACCOUNT_WINDOW_MS = 15 * 60 * 1000;

function getStorageKey(userId: string, role: TourRole): string {
  return `${LOCAL_STORAGE_PREFIX}:${userId}:${role}`;
}

function readLocalRecord(userId: string, role: TourRole): PersistedTourRecord | null {
  if (typeof window === "undefined" || !userId) return null;
  try {
    const raw = localStorage.getItem(getStorageKey(userId, role));
    if (!raw) return null;
    return JSON.parse(raw) as PersistedTourRecord;
  } catch {
    return null;
  }
}

function writeLocalRecord(record: PersistedTourRecord): void {
  if (typeof window === "undefined" || !record.userId) return;
  try {
    localStorage.setItem(getStorageKey(record.userId, record.role), JSON.stringify(record));
  } catch {
    // Ignore quota errors safely
  }
}

function createInitialRecord(userId: string, role: TourRole, tour: TourDefinition): PersistedTourRecord {
  return {
    userId,
    role,
    tourId: tour.tourId,
    currentStepIndex: 0,
    currentStepId: tour.steps[0]?.stepId || null,
    completedSteps: [],
    skippedSteps: [],
    status: "NOT_STARTED",
    mode: "explanation",
    existingUserInvited: false,
    lastUpdatedAt: new Date().toISOString(),
    completedAt: null,
  };
}

function parseCreatedAtUtcMs(createdAtStr: string | null): number {
  if (!createdAtStr) return Number.NaN;
  const normalized =
    createdAtStr.includes(" ") && !createdAtStr.includes("T")
      ? createdAtStr.replace(" ", "T")
      : createdAtStr;
  const parsed = parseUtcDate(normalized);
  return parsed ? parsed.getTime() : Number.NaN;
}

export function markJustRegistered(role?: string | null): void {
  if (typeof window !== "undefined") {
    try {
      sessionStorage.setItem(JUST_REGISTERED_SESSION_KEY, role || "true");
    } catch {}
  }
  useOnboardingStore.getState().resetOnLogout();
}

export function consumeJustRegistered(): boolean {
  if (typeof window === "undefined") return false;
  try {
    const val = sessionStorage.getItem(JUST_REGISTERED_SESSION_KEY);
    if (val) {
      sessionStorage.removeItem(JUST_REGISTERED_SESSION_KEY);
      return true;
    }
  } catch {}
  return false;
}

interface OnboardingState {
  // Active identity
  userId: string | null;
  userName: string | null;
  activeRole: TourRole | null;
  hydratedToken: string | null;
  isHydrated: boolean;
  isNewUser: boolean;

  // Server-backed onboarding map (all tours for current authenticated user)
  recordsByTourId: PersistedOnboardingMap;

  // Live UI state
  welcomeModalMode: "none" | "welcome" | "existing_invite" | "resume_prompt" | "completed";
  isTourActive: boolean;
  currentStepIndex: number;
  tourMode: TourMode;
  missingTargetStepId: string | null;

  // Actions
  hydrateForUser: (params: {
    token: string | null;
    role: TourRole;
    pathname?: string | null;
  }) => Promise<void>;
  resetOnLogout: () => void;

  openWelcomeModal: (variant?: "welcome" | "existing_invite") => void;
  dismissWelcomeModal: (action: "explore" | "skip") => Promise<void>;

  startTour: (mode?: TourMode, startIndex?: number) => Promise<void>;
  resumeTour: () => Promise<void>;
  restartTour: (mode?: TourMode) => Promise<void>;

  nextStep: () => Promise<void>;
  prevStep: () => Promise<void>;
  skipCurrentStep: () => Promise<void>;
  skipTour: () => Promise<void>;
  finishTour: () => Promise<void>;
  pauseTour: () => Promise<void>;
  setTourMode: (mode: TourMode) => Promise<void>;
  setMissingTargetStepId: (stepId: string | null) => void;
  closeCompletedModal: () => void;
}

function getSyncToken(hydratedToken: string | null): string | null {
  if (hydratedToken) return hydratedToken;
  if (typeof window !== "undefined") return localStorage.getItem("token");
  return null;
}

async function syncOnboardingToBackend(
  token: string | null,
  recordsByTourId: PersistedOnboardingMap
): Promise<void> {
  if (!token) return;
  try {
    await apiFetch("/preferences", {
      token,
      method: "PUT",
      body: JSON.stringify({
        onboarding_state: JSON.stringify(recordsByTourId),
      }),
    });
  } catch {
    // Graceful non-blocking degradation: localStorage remains source of truth if offline
  }
}

export const useOnboardingStore = create<OnboardingState>((set, get) => ({
  userId: null,
  userName: null,
  activeRole: null,
  hydratedToken: null,
  isHydrated: false,
  isNewUser: false,
  recordsByTourId: {},

  welcomeModalMode: "none",
  isTourActive: false,
  currentStepIndex: 0,
  tourMode: "explanation",
  missingTargetStepId: null,

  resetOnLogout: () => {
    set({
      userId: null,
      userName: null,
      activeRole: null,
      hydratedToken: null,
      isHydrated: false,
      isNewUser: false,
      recordsByTourId: {},
      welcomeModalMode: "none",
      isTourActive: false,
      currentStepIndex: 0,
      missingTargetStepId: null,
    });
  },

  hydrateForUser: async ({ token, role, pathname }) => {
    const activeToken =
      token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) return;

    const currentState = get();
    // Skip duplicate hydration only for the SAME authenticated session token
    if (
      currentState.isHydrated &&
      currentState.hydratedToken === activeToken &&
      (currentState.isTourActive || currentState.activeRole === role)
    ) {
      return;
    }

    // Clear stale in-memory state if switching to a different account/session token
    if (currentState.hydratedToken && currentState.hydratedToken !== activeToken) {
      get().resetOnLogout();
    }

    // Protect exam-taking, public forms, and auth pages from unexpected hydration popups
    const isProtectedRoute =
      !pathname ||
      pathname.startsWith("/exam") ||
      pathname.startsWith("/forms") ||
      pathname.startsWith("/custom-forms") ||
      pathname.startsWith("/login") ||
      pathname.startsWith("/register");

    try {
      const [meRes, prefRes] = await Promise.all([
        apiFetch("/auth/me", { token: activeToken }).catch(() => null),
        apiFetch("/preferences", { token: activeToken }).catch(() => null),
      ]);

      let userId = "";
      let userName: string | null = null;
      let createdAtStr: string | null = null;

      if (meRes && meRes.ok) {
        const me = await meRes.json().catch(() => null);
        if (me?.id) {
          userId = String(me.id);
          userName = me.full_name || null;
          createdAtStr = me.created_at || null;
        }
      }

      if (!userId) {
        // Fallback user isolation key from localStorage fullName + role if /auth/me failed temporarily
        const fallbackName =
          typeof window !== "undefined" ? localStorage.getItem("fullName") : null;
        userId = fallbackName ? `local_${fallbackName}_${role}` : `anon_${role}`;
        userName = fallbackName;
      }

      let remoteMap: PersistedOnboardingMap = {};
      if (prefRes && prefRes.ok) {
        const pref = await prefRes.json().catch(() => null);
        if (pref?.onboarding_state && typeof pref.onboarding_state === "string") {
          try {
            const parsed = JSON.parse(pref.onboarding_state);
            if (parsed && typeof parsed === "object") {
              remoteMap = parsed;
            }
          } catch {}
        }
      }

      const tour = getTourByRole(role);
      const localRecord = readLocalRecord(userId, role);
      const remoteRecord = remoteMap[tour.tourId];

      // Pick the freshest record belonging strictly to this userId + role (supporting cross-device remote DB sync)
      let activeRecord: PersistedTourRecord | null = null;
      if (
        remoteRecord &&
        remoteRecord.role === role &&
        (!remoteRecord.userId ||
          remoteRecord.userId === userId ||
          remoteRecord.userId.startsWith("local_") ||
          remoteRecord.userId.startsWith("anon_"))
      ) {
        activeRecord = { ...remoteRecord, userId };
      }
      if (
        localRecord &&
        localRecord.userId === userId &&
        localRecord.role === role &&
        (!activeRecord ||
          new Date(localRecord.lastUpdatedAt).getTime() >
            new Date(activeRecord.lastUpdatedAt).getTime())
      ) {
        activeRecord = localRecord;
      }

      if (!activeRecord) {
        activeRecord = createInitialRecord(userId, role, tour);
      }

      const updatedMap: PersistedOnboardingMap = {
        ...remoteMap,
        [tour.tourId]: activeRecord,
      };
      writeLocalRecord(activeRecord);

      // Determine if user is newly registered vs pre-existing returning user (strict UTC comparison)
      const justRegistered = consumeJustRegistered();
      let accountAgeMs = Infinity;
      const parsedTime = parseCreatedAtUtcMs(createdAtStr);
      if (!Number.isNaN(parsedTime)) {
        accountAgeMs = Date.now() - parsedTime;
      }
      const isNewUser =
        justRegistered || (accountAgeMs >= -60_000 && accountAgeMs < NEW_ACCOUNT_WINDOW_MS);

      let nextWelcomeMode: OnboardingState["welcomeModalMode"] = "none";
      const currentlyInTour = get().isTourActive;

      // Only brand-new users receive the automatic welcome popup; existing users are never interrupted
      if (!isProtectedRoute && !currentlyInTour) {
        if (activeRecord.status === "NOT_STARTED") {
          if (isNewUser) {
            nextWelcomeMode = "welcome";
          }
        } else if (activeRecord.status === "IN_PROGRESS") {
          nextWelcomeMode = "resume_prompt";
        }
      }

      set({
        userId,
        userName,
        activeRole: role,
        hydratedToken: activeToken,
        isHydrated: true,
        isNewUser,
        recordsByTourId: updatedMap,
        currentStepIndex: Math.min(
          Math.max(0, activeRecord.currentStepIndex || 0),
          Math.max(0, tour.steps.length - 1)
        ),
        tourMode: activeRecord.mode || "explanation",
        welcomeModalMode: currentlyInTour ? "none" : nextWelcomeMode,
      });
    } catch {
      set({ isHydrated: true, hydratedToken: activeToken, activeRole: role });
    }
  },

  openWelcomeModal: (variant = "welcome") => {
    set({ welcomeModalMode: variant, isTourActive: false });
  },

  dismissWelcomeModal: async (action) => {
    const { userId, activeRole, recordsByTourId } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const status: TourStatus = action === "skip" ? "SKIPPED" : existing.status === "IN_PROGRESS" ? "IN_PROGRESS" : "SKIPPED";
    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      status,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      welcomeModalMode: "none",
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  startTour: async (mode, startIndex = 0) => {
    const { userId, activeRole, recordsByTourId, tourMode } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const chosenMode = mode || tourMode || "explanation";
    const safeIndex = Math.min(Math.max(0, startIndex), Math.max(0, tour.steps.length - 1));
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: safeIndex,
      currentStepId: tour.steps[safeIndex]?.stepId || null,
      status: "IN_PROGRESS",
      mode: chosenMode,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);

    set({
      welcomeModalMode: "none",
      isTourActive: true,
      currentStepIndex: safeIndex,
      tourMode: chosenMode,
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  resumeTour: async () => {
    const { activeRole, recordsByTourId, startTour } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const record = recordsByTourId[tour.tourId];
    const index = record ? record.currentStepIndex : 0;
    await startTour(record?.mode || "explanation", index);
  },

  restartTour: async (mode) => {
    const { userId, activeRole, recordsByTourId, tourMode } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const chosenMode = mode || tourMode || "explanation";

    const resetRecord: PersistedTourRecord = {
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: 0,
      currentStepId: tour.steps[0]?.stepId || null,
      completedSteps: [],
      skippedSteps: [],
      status: "IN_PROGRESS",
      mode: chosenMode,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
      completedAt: null,
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: resetRecord };
    writeLocalRecord(resetRecord);

    set({
      welcomeModalMode: "none",
      isTourActive: true,
      currentStepIndex: 0,
      tourMode: chosenMode,
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  nextStep: async () => {
    const { userId, activeRole, currentStepIndex, recordsByTourId, tourMode, finishTour } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const currentStep = tour.steps[currentStepIndex];
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const completedSet = new Set(existing.completedSteps || []);
    if (currentStep) completedSet.add(currentStep.stepId);

    if (currentStepIndex >= tour.steps.length - 1) {
      await finishTour();
      return;
    }

    const nextIdx = currentStepIndex + 1;
    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: nextIdx,
      currentStepId: tour.steps[nextIdx]?.stepId || null,
      completedSteps: Array.from(completedSet),
      status: "IN_PROGRESS",
      mode: tourMode,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      currentStepIndex: nextIdx,
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  prevStep: async () => {
    const { userId, activeRole, currentStepIndex, recordsByTourId, tourMode } = get();
    if (currentStepIndex <= 0) return;

    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);
    const prevIdx = currentStepIndex - 1;

    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: prevIdx,
      currentStepId: tour.steps[prevIdx]?.stepId || null,
      status: "IN_PROGRESS",
      mode: tourMode,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      currentStepIndex: prevIdx,
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  skipCurrentStep: async () => {
    const { userId, activeRole, currentStepIndex, recordsByTourId, tourMode, finishTour } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const currentStep = tour.steps[currentStepIndex];
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const skippedSet = new Set(existing.skippedSteps || []);
    if (currentStep) skippedSet.add(currentStep.stepId);

    if (currentStepIndex >= tour.steps.length - 1) {
      await finishTour();
      return;
    }

    const nextIdx = currentStepIndex + 1;
    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: nextIdx,
      currentStepId: tour.steps[nextIdx]?.stepId || null,
      skippedSteps: Array.from(skippedSet),
      status: "IN_PROGRESS",
      mode: tourMode,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      currentStepIndex: nextIdx,
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  skipTour: async () => {
    const { userId, activeRole, currentStepIndex, recordsByTourId, tourMode } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex,
      currentStepId: tour.steps[currentStepIndex]?.stepId || null,
      status: "SKIPPED",
      mode: tourMode,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      isTourActive: false,
      welcomeModalMode: "none",
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  pauseTour: async () => {
    const { userId, activeRole, currentStepIndex, recordsByTourId, tourMode } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex,
      currentStepId: tour.steps[currentStepIndex]?.stepId || null,
      status: "IN_PROGRESS",
      mode: tourMode,
      existingUserInvited: true,
      lastUpdatedAt: new Date().toISOString(),
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      isTourActive: false,
      welcomeModalMode: "resume_prompt",
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  finishTour: async () => {
    const { userId, activeRole, recordsByTourId, tourMode } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const completedSet = new Set(existing.completedSteps || []);
    const lastStep = tour.steps[tour.steps.length - 1];
    if (lastStep) completedSet.add(lastStep.stepId);

    const now = new Date().toISOString();
    const updatedRecord: PersistedTourRecord = {
      ...existing,
      userId: effectiveUserId,
      role,
      tourId: tour.tourId,
      currentStepIndex: Math.max(0, tour.steps.length - 1),
      currentStepId: lastStep?.stepId || null,
      completedSteps: Array.from(completedSet),
      status: "COMPLETED",
      mode: tourMode,
      existingUserInvited: true,
      lastUpdatedAt: now,
      completedAt: now,
    };

    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({
      isTourActive: false,
      welcomeModalMode: "completed",
      missingTargetStepId: null,
      recordsByTourId: updatedMap,
    });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  setTourMode: async (mode) => {
    const { userId, activeRole, recordsByTourId } = get();
    const role = activeRole || "teacher";
    const tour = getTourByRole(role);
    const effectiveUserId = userId || `anon_${role}`;
    const existing = recordsByTourId[tour.tourId] || createInitialRecord(effectiveUserId, role, tour);

    const updatedRecord: PersistedTourRecord = {
      ...existing,
      mode,
      lastUpdatedAt: new Date().toISOString(),
    };
    const updatedMap = { ...recordsByTourId, [tour.tourId]: updatedRecord };
    writeLocalRecord(updatedRecord);
    set({ tourMode: mode, recordsByTourId: updatedMap });

    const token = getSyncToken(get().hydratedToken);
    await syncOnboardingToBackend(token, updatedMap);
  },

  setMissingTargetStepId: (stepId) => {
    set({ missingTargetStepId: stepId });
  },

  closeCompletedModal: () => {
    set({ welcomeModalMode: "none" });
  },
}));
