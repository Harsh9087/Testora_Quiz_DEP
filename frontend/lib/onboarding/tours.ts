import { TourDefinition, TourRole } from "./types";

export const TEACHER_TOUR: TourDefinition = {
  tourId: "teacher_tour_v1",
  role: "teacher",
  title: "Teacher Command Center Tour",
  description:
    "Step-by-step walkthrough of assessment creation, question studio, student directories, live proctoring, gradebook, certificates, AI forms, and mock tests.",
  steps: [
    {
      stepId: "teacher-dashboard",
      targetSelector: '[data-tour="teacher-overview-header"]',
      route: "/dashboard/teacher",
      tab: "overview",
      title: "Teacher Dashboard",
      description:
        "Welcome to your Teacher Dashboard. This is your central workspace for managing assessments, students and teaching activities.",
      ctaText: "Explore Workspace",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-create-assessment",
      targetSelector: '[data-tour="teacher-quick-create"]',
      fallbackSelector: '[data-tour="teacher-kpi-assessments"]',
      route: "/dashboard/teacher",
      tab: "overview",
      title: "Create Assessment",
      description:
        "Create your own examination or use AI to generate questions from topics and learning materials.",
      ctaText: "Click here to explore assessment creation.",
      placement: "bottom",
      interactiveAllowed: true,
      interactiveHint: "Click the highlighted 'Create Assessment' button to open the Assessment Wizard.",
      nextStepCondition: "click_target",
      optionalSkip: true,
    },
    {
      stepId: "teacher-create-wizard",
      targetSelector: '[data-tour="teacher-create-panel"]',
      route: "/dashboard/teacher",
      tab: "create",
      title: "AI & Manual Quiz Wizard",
      description:
        "Choose an Existing Knowledge Base, upload a PDF/DOCX, describe a topic with AI Prompt, or snap a textbook page to build your exam in 4 guided steps.",
      ctaText: "Safe draft mode — nothing is published until you launch",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-question-studio",
      targetSelector: '[data-tour="teacher-bank-panel"]',
      route: "/dashboard/teacher",
      tab: "bank",
      title: "Question Studio & Bank",
      description:
        "Review, edit and organize questions. Customize answers, explanations, formulas and diagrams where supported.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-knowledge-base",
      targetSelector: '[data-tour="teacher-kb-panel"]',
      route: "/dashboard/teacher",
      tab: "kb",
      title: "Knowledge Base",
      description:
        "Upload and manage learning materials that can be used as sources for assessment creation.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-student-directory",
      targetSelector: '[data-tour="teacher-students-panel"]',
      route: "/dashboard/teacher",
      tab: "students",
      title: "Student Directory",
      description:
        "Organize your students into directories and manage candidate information.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-live-assessments",
      targetSelector: '[data-tour="teacher-exams-panel"]',
      route: "/dashboard/teacher",
      tab: "exams",
      title: "Live Assessments",
      description:
        "View your examinations, manage published tests, copy exam codes or QR flyers, and monitor assessment activity.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-live-proctoring",
      targetSelector: '[data-tour="teacher-nav-proctoring"]',
      fallbackSelector: '[data-tour="teacher-exams-panel"]',
      route: "/dashboard/teacher",
      tab: "exams",
      title: "Live Proctoring",
      description:
        "Monitor examination activity in real time, track active candidates, and review available proctoring events.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-gradebook",
      targetSelector: '[data-tour="teacher-reports-panel"]',
      route: "/dashboard/teacher",
      tab: "reports",
      title: "Gradebook & Results",
      description:
        "Review examination results, evaluate student performance and understand assessment outcomes.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-certificates",
      targetSelector: '[data-tour="teacher-certificates-panel"]',
      route: "/dashboard/teacher",
      tab: "certificates",
      title: "Certificate Management",
      description:
        "Generate and manage tamper-proof digital certificates for eligible students.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-ai-form-builder",
      targetSelector: '[data-tour="teacher-custom-forms-panel"]',
      route: "/dashboard/teacher",
      tab: "custom-forms",
      title: "AI Form Builder",
      description:
        "Create registration forms, surveys and other custom forms in seconds using AI assistance.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-mock-tests",
      targetSelector: '[data-tour="teacher-mock-tests-panel"]',
      route: "/dashboard/teacher",
      tab: "mock-tests",
      title: "Mock Test Library",
      description:
        "Explore available mock tests and practice assessment resources you can review or share.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "teacher-help-settings",
      targetSelector: '[data-tour="tour-launcher-btn"]',
      fallbackSelector: '[data-tour="settings-help-section"]',
      route: "/dashboard/settings",
      title: "Help & Settings",
      description:
        "Manage your theme, accessibility and notification preferences, and restart this guided tour anytime from the Guided Tour button or Help & Support.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
  ],
};

export const STUDENT_TOUR: TourDefinition = {
  tourId: "student_tour_v1",
  role: "student",
  title: "Student Assessment Portal Tour",
  description:
    "Guided walkthrough of assigned examinations, exam-taking workflow, submissions, mock tests, study materials, certificates, and settings.",
  steps: [
    {
      stepId: "student-dashboard",
      targetSelector: '[data-tour="student-hero-banner"]',
      route: "/dashboard/student",
      tab: "assigned",
      title: "Student Dashboard",
      description:
        "Welcome to your Student Dashboard! Your examinations, practice activities and learning resources are organized here.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-available-exams",
      targetSelector: '[data-tour="student-exam-filters"]',
      route: "/dashboard/student",
      tab: "assigned",
      title: "Available Examinations",
      description:
        "Find your assigned and scheduled examinations here. Filter quickly by Total, Upcoming, Ongoing, or Ended tests.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-enter-exam",
      targetSelector: '[data-tour="student-direct-code-box"]',
      route: "/dashboard/student",
      tab: "assigned",
      title: "Enter Exam",
      description:
        "Use the available exam code or your assigned examination card link to access an examination room.",
      placement: "top",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-exam-workflow-guide",
      targetSelector: '[data-tour="student-exams-grid"]',
      route: "/dashboard/student",
      tab: "assigned",
      title: "Instructions, Exam HUD, Autosave & Submission",
      description:
        "When you open an exam: (1) Read the exam instructions & marking scheme first, (2) Navigate questions & watch your live timer, (3) Rely on automatic answer saving, and (4) Review and submit when finished. (No real exam is started during this tour.)",
      placement: "top",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-results-submissions",
      targetSelector: '[data-tour="student-tab-submissions"]',
      fallbackSelector: '[data-tour="student-submissions-panel"]',
      route: "/dashboard/student",
      tab: "submissions",
      title: "Results & Submissions",
      description:
        "View your released results, scores, question-by-question answers, and examination history.",
      placement: "bottom",
      interactiveAllowed: true,
      interactiveHint: "Click to view your Results & Submissions history.",
      nextStepCondition: "click_target",
      optionalSkip: true,
    },
    {
      stepId: "student-mastery-progress",
      targetSelector: '[data-tour="student-progress-panel"]',
      fallbackSelector: '[data-tour="student-tab-progress"]',
      route: "/dashboard/student",
      tab: "progress",
      title: "Performance Mastery",
      description:
        "Track your score progression, subject accuracy, and topic mastery trends across attempts.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-mock-tests",
      targetSelector: '[data-tour="student-mock-tests-panel"]',
      fallbackSelector: '[data-tour="student-tab-mock-tests"]',
      route: "/dashboard/student",
      tab: "mock-tests",
      title: "Mock Test Library",
      description:
        "Practice with available 100% free mock tests across JEE, NEET, Engineering and PYQs to boost your preparation.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-placement-tests",
      targetSelector: '[data-tour="student-company-tests-panel"]',
      fallbackSelector: '[data-tour="student-tab-company-tests"]',
      route: "/dashboard/student",
      tab: "company-tests",
      title: "Placement Arena",
      description:
        "Explore company-specific placement preparation tests including TCS, Infosys, HCL and Wipro.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-study-materials",
      targetSelector: '[data-tour="student-study-materials-panel"]',
      fallbackSelector: '[data-tour="student-tab-study-materials"]',
      route: "/dashboard/student",
      tab: "study-materials",
      title: "Study Materials",
      description:
        "Explore curated semester notes, DSA sheets and placement preparation resources.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-certificates",
      targetSelector: '[data-tour="student-certificates-panel"]',
      fallbackSelector: '[data-tour="student-tab-certificates"]',
      route: "/dashboard/student",
      tab: "certificates",
      title: "My Certificates",
      description:
        "Access your eligible digital certificates, cryptographic verification codes and downloadable PDFs.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "student-help-settings",
      targetSelector: '[data-tour="tour-launcher-btn"]',
      fallbackSelector: '[data-tour="settings-help-section"]',
      route: "/dashboard/settings",
      title: "Help & Settings",
      description:
        "Customize fonts, theme and accessibility settings, or restart this guided tour anytime from Help & Settings.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
  ],
};

export const ADMIN_TOUR: TourDefinition = {
  tourId: "admin_tour_v1",
  role: "admin",
  title: "Administration Control Center Tour",
  description:
    "Platform governance tour covering Executive Overview, Users, Institutions, Assessments, Mock Tests, Credits, Audit Trail and Settings.",
  steps: [
    {
      stepId: "admin-overview",
      targetSelector: '[data-tour="admin-overview-header"]',
      route: "/admin",
      title: "Admin Executive Overview",
      description:
        "Welcome to the TestoraQuiz Administration Console. Monitor platform-wide KPIs, user growth, active assessments and revenue.",
      placement: "bottom",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-users",
      targetSelector: '[data-tour="admin-nav-users"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/users",
      title: "User Management",
      description:
        "Inspect, search and manage Teacher, Student and Administrative accounts across the platform.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-institutions",
      targetSelector: '[data-tour="admin-nav-institutions"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/institutions",
      title: "Institution Management",
      description:
        "Manage registered institutions, departments and institutional onboarding configurations.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-exams",
      targetSelector: '[data-tour="admin-nav-exams"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/exams",
      title: "Assessment Management",
      description:
        "Oversee all platform examinations, publication states, schedules and candidate submission rates.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-mock-tests",
      targetSelector: '[data-tour="admin-nav-mock-tests"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/mock-tests",
      title: "Mock Test Management",
      description:
        "Manage official practice mock tests, question banks and availability in the Mock Test Library.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-analytics-credits",
      targetSelector: '[data-tour="admin-nav-credits"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/credits",
      title: "Payments & Credit Analytics",
      description:
        "Audit Razorpay revenue transactions, circulating credits, bonus allocations and vouchers.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
    {
      stepId: "admin-settings",
      targetSelector: '[data-tour="admin-nav-settings"]',
      fallbackSelector: '[data-tour="admin-overview-header"]',
      route: "/admin/settings",
      title: "Administrative Settings & Diagnostics",
      description:
        "Configure global credit quotas, signup bonuses and platform health diagnostics. Restart this tour anytime from the header Help button.",
      placement: "right",
      interactiveAllowed: false,
      nextStepCondition: "manual",
      optionalSkip: true,
    },
  ],
};

export function resolveTourRole(rawRole?: string | null, pathname?: string | null): TourRole {
  if (pathname?.startsWith("/admin")) {
    return "admin";
  }
  if (pathname?.startsWith("/dashboard/student")) {
    return "student";
  }
  if (rawRole === "super_admin" || rawRole === "inst_admin") {
    return pathname?.startsWith("/dashboard/teacher") ? "teacher" : "admin";
  }
  if (rawRole === "student") {
    return "student";
  }
  return "teacher";
}

export function getTourByRole(role: TourRole): TourDefinition {
  switch (role) {
    case "student":
      return STUDENT_TOUR;
    case "admin":
      return ADMIN_TOUR;
    case "teacher":
    default:
      return TEACHER_TOUR;
  }
}
