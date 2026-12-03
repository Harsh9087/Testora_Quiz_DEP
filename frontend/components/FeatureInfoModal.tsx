"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import {
  X,
  ArrowRight,
  CheckCircle2,
  Sparkles,
  BookOpen,
  GraduationCap,
  Award,
  Wand2,
  ShieldCheck,
  BarChart3,
  Clock,
  Layers,
  Lock,
  Radio,
  Database,
  FileText,
  Sliders,
  Zap,
  QrCode,
  Share2,
  ExternalLink,
  CheckSquare,
} from "lucide-react";
import { apiFetch } from "../lib/api";

export type FeatureInfoKey =
  | "mock-tests"
  | "certificates"
  | "ai-form-builder"
  | "teacher-studio"
  | "student-portal"
  | "proctor"
  | "gradebook"
  | "knowledge-base"
  | "ai-blueprint"
  | "question-editor"
  | "scheduling"
  | "gateway"
  | "dual-sync"
  | "scientific-toolset"
  | "atomic-submit"
  | "fullscreen-lockdown"
  | "tab-switch-tracker"
  | "devtools-block"
  | "websocket-broadcast"
  | "objective-scoring"
  | "topic-heatmaps"
  | "subjective-ai"
  | "export-pdf";

interface FeatureHighlightMetric {
  label: string;
  value: string;
}

interface FeatureDetailSpec {
  key: FeatureInfoKey;
  badge: string;
  title: string;
  subtitle: string;
  overview: string;
  accent: "blue" | "emerald" | "purple" | "orange" | "rose";
  icon: React.ComponentType<{ className?: string }>;
  highlights: string[];
  workflowSteps: { title: string; detail: string }[];
  metrics: FeatureHighlightMetric[];
  primaryLabelLoggedOut: string;
  primaryHrefLoggedOut: string;
  primaryLabelLoggedIn: string;
  primaryHrefLoggedInTeacher: string;
  primaryHrefLoggedInStudent: string;
  secondaryLink?: { label: string; href: string };
}

const FEATURE_CATALOG: Record<FeatureInfoKey, FeatureDetailSpec> = {
  "mock-tests": {
    key: "mock-tests",
    badge: "Mock Test Library",
    title: "Practice Smarter with Curated Mock Assessments",
    subtitle: "Free full-length timed mock exams, company placement tests, and instant answer explanations.",
    overview:
      "Explore structured exam simulations designed to mirror real academic and corporate placement tests. Filter by recruiting company, difficulty tier, or topic mastery, practice at zero cost for registered students, and unlock specialized placement test packs seamlessly.",
    accent: "blue",
    icon: GraduationCap,
    highlights: [
      "Full-length simulated exam interface with section-wise question palette",
      "Company-targeted placement packs (TCS, Infosys, Wipro, and general aptitude)",
      "Instant scorecards with step-by-step question explanations and accuracy breakdown",
      "Difficulty levels (Easy, Medium, Hard) and free practice tests with 0 credit cost",
      "Topic-wise performance tracking across Aptitude, Reasoning, Verbal, and CS Core",
      "Seamless mobile and desktop exam player with continuous progress sync",
    ],
    workflowSteps: [
      {
        title: "Select Company or Topic",
        detail: "Browse free practice series or specialized corporate placement mocks by difficulty.",
      },
      {
        title: "Attempt Timed Simulation",
        detail: "Experience a realistic CBT exam screen with mark-for-review and live countdown.",
      },
      {
        title: "Review Detailed Solutions",
        detail: "Analyze right vs. wrong choices immediately after submission to close concept gaps.",
      },
    ],
    metrics: [
      { label: "Free Practice Access", value: "0 Credits" },
      { label: "Question Palette", value: "Real CBT Mode" },
      { label: "Result Feedback", value: "Instant + Solutions" },
    ],
    primaryLabelLoggedOut: "Sign In to Practice Mock Tests",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student?tab=mock-tests",
    primaryLabelLoggedIn: "Open Mock Tests in Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher?tab=mock-tests",
    primaryHrefLoggedInStudent: "/dashboard/student?tab=mock-tests",
  },
  certificates: {
    key: "certificates",
    badge: "Certificate Studio",
    title: "Verifiable Academic & FDP Certificate Management",
    subtitle: "Issue branded digital credentials with QR codes, unique verification hashes, and bulk delivery.",
    overview:
      "Design institutional certificates for exams, workshops, and Faculty Development Programs (FDPs). Every issued certificate receives a unique Verification ID and QR code that employers, universities, or accreditation committees can verify publicly against issued database records in one click.",
    accent: "blue",
    icon: Award,
    highlights: [
      "Custom institute branding with institution logo, principal/organizer signatures, and seal",
      "Unique verification URL & scannable QR code embedded cleanly on every certificate",
      "Rule-based auto-issuance when candidates cross configured passing thresholds",
      "Bulk issuance for cohorts via exam completions or CSV/roster upload",
      "High-resolution PDF download and direct candidate portal access",
      "Public employer verification endpoint requiring zero login",
    ],
    workflowSteps: [
      {
        title: "Configure Template & Signatories",
        detail: "Select a certificate layout, upload institution branding, and set passing criteria.",
      },
      {
        title: "Auto-Generate Upon Assessment",
        detail: "Qualifying participants immediately receive their unique Credential ID.",
      },
      {
        title: "Publicly Verify Authenticity",
        detail: "Anyone scanning the QR code or visiting the verify link confirms issuer, date, and holder.",
      },
    ],
    metrics: [
      { label: "Authenticity", value: "QR + Unique Hash" },
      { label: "Output Format", value: "Print-Ready PDF" },
      { label: "Issuance Mode", value: "Auto or Bulk" },
    ],
    primaryLabelLoggedOut: "Sign In as Faculty to Issue Certificates",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher?tab=certificates",
    primaryLabelLoggedIn: "Open Certificate Studio",
    primaryHrefLoggedInTeacher: "/dashboard/teacher?tab=certificates",
    primaryHrefLoggedInStudent: "/dashboard/student?tab=certificates",
    secondaryLink: {
      label: "Verify a Sample Certificate",
      href: "/verify-certificate/demo",
    },
  },
  "ai-form-builder": {
    key: "ai-form-builder",
    badge: "AI Form Studio",
    title: "Build Smart Institutional Forms from a Single Prompt",
    subtitle: "Create admission forms, FDP feedback surveys, and event registrations in seconds.",
    overview:
      "Describe the form you need in plain English and let AI generate structured fields, validation rules, star ratings, dropdown choices, and section logic. Publish instantly with a clean short link and scannable QR code, then export all collected responses to Excel or CSV.",
    accent: "orange",
    icon: Wand2,
    highlights: [
      "Prompt-to-form AI synthesis supporting admissions, feedback, quizzes, and consent forms",
      "Adaptive field types: short/long text, dropdowns, checkboxes, rating scales, and emails",
      "Zero coding needed with instant field reordering, required toggles, and custom themes",
      "1-click public sharing via direct link or downloadable QR poster",
      "Real-time response table with instant search and spreadsheet export",
      "Seamless mobile responsiveness so students can submit on any smartphone",
    ],
    workflowSteps: [
      {
        title: "Describe Your Form",
        detail: "Enter a short prompt like 'Class 11 Admission Form with stream choice and percentage'.",
      },
      {
        title: "Customize Fields & Validation",
        detail: "Refine generated fields, mark mandatory inputs, and preview mobile layout.",
      },
      {
        title: "Share Link or QR & Collect",
        detail: "Distribute via WhatsApp, email, or noticeboard QR and download responses anytime.",
      },
    ],
    metrics: [
      { label: "Creation Time", value: "< 15 Seconds" },
      { label: "Sharing", value: "Short Link + QR" },
      { label: "Export", value: "CSV / Excel" },
    ],
    primaryLabelLoggedOut: "Sign In to Launch AI Form Studio",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher#custom-forms",
    primaryLabelLoggedIn: "Open AI Form Studio",
    primaryHrefLoggedInTeacher: "/dashboard/teacher#custom-forms",
    primaryHrefLoggedInStudent: "/dashboard/student?tab=custom-forms",
  },
  "teacher-studio": {
    key: "teacher-studio",
    badge: "Instructor Studio",
    title: "Create Smart Tests, Question Banks & Study Material",
    subtitle: "5 AI synthesis modes, PDF/DOCX import, randomized scheduling, and automated grading.",
    overview:
      "Testora Quiz Instructor Studio gives faculty an all-in-one workspace to author assessments rapidly. Upload lecture notes or syllabus PDFs, generate Bloom's taxonomy-aligned questions, edit rich LaTeX/code blocks, schedule timed access windows, and publish to students with a single passcode.",
    accent: "blue",
    icon: BookOpen,
    highlights: [
      "5 Question Generation Modes: Prompt, Syllabus PDF/DOCX, Topic Blueprint, Manual, & Bank Import",
      "Mixed Question Support: Single/Multi-MCQ, Numerical Range, Short Answer, & Long Subjective",
      "Configurable marking rules: per-question weights, negative marking, and shuffle toggles",
      "Scheduled exam windows with unique access passcodes & max-attempt controls",
      "Built-in live proctoring telemetry and instant violation alerts per candidate",
      "1-click CSV, Excel, and PDF evaluation reports mapped cleanly for accreditation",
    ],
    workflowSteps: [
      {
        title: "Upload Context or Enter Topic",
        detail: "Provide a syllabus document, lecture PDF, or textbook chapter outline.",
      },
      {
        title: "Review & Fine-Tune Questions",
        detail: "Inspect AI drafts, adjust difficulty distribution, and configure negative marking.",
      },
      {
        title: "Publish Passcode & Monitor Live",
        detail: "Share the 6-character exam passcode and watch real-time candidate progress.",
      },
    ],
    metrics: [
      { label: "Generation Modes", value: "5 AI + Manual" },
      { label: "Question Formats", value: "MCQ + Subjective" },
      { label: "Export Formats", value: "PDF / Excel / CSV" },
    ],
    primaryLabelLoggedOut: "Sign In as Instructor to Open Studio",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Instructor Studio",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "student-portal": {
    key: "student-portal",
    badge: "Candidate Workspace",
    title: "Distraction-Free Online Examination Environment",
    subtitle: "Passcode-protected exam gateway with dual autosave, color palette, and built-in tools.",
    overview:
      "Built to keep every student's attempt reliable even on unstable mobile networks. Candidates join in one step using an exam passcode, navigate smoothly across sections using the status palette, save answers continuously, and get exact server-enforced timing.",
    accent: "emerald",
    icon: GraduationCap,
    highlights: [
      "Instant access via 6-character assessment passcode without complex setup",
      "Color-coded question palette (Answered, Marked for Review, Skipped, Not Visited)",
      "Continuous server + local browser autosave protecting every response on disconnect",
      "Built-in scientific calculator and clear timer warnings",
      "Server-authoritative countdown ensuring fair start/end timing across devices",
      "Immediate scorecard and certificate unlock when enabled by the instructor",
    ],
    workflowSteps: [
      {
        title: "Enter Exam Passcode",
        detail: "Launch from your dashboard or enter the passcode shared by your faculty supervisor.",
      },
      {
        title: "Navigate & Flag Questions",
        detail: "Switch freely between sections, mark tricky items for review, and check remaining time.",
      },
      {
        title: "Atomic Submission & Receipt",
        detail: "Submit cleanly or let the server finalize automatically at 00:00 with zero data loss.",
      },
    ],
    metrics: [
      { label: "Autosave Reliability", value: "Dual Sync" },
      { label: "Network Tolerance", value: "Low-Bandwidth Ready" },
      { label: "Timing Source", value: "Server Enforced" },
    ],
    primaryLabelLoggedOut: "Sign In as Candidate",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student",
    primaryLabelLoggedIn: "Open Candidate Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  proctor: {
    key: "proctor",
    badge: "Exam Integrity Engine",
    title: "Live Anti-Cheating Telemetry & Faculty Monitoring",
    subtitle: "Fullscreen lockdown, tab-switch enforcement, clipboard blocking, and WebSocket alerts.",
    overview:
      "Maintain academic integrity without intrusive third-party plugins. Testora Quiz tracks window focus, tab switches, fullscreen exits, and copy/DevTools shortcuts in the browser, streaming live telemetry over WebSockets directly to the supervising faculty dashboard.",
    accent: "rose",
    icon: ShieldCheck,
    highlights: [
      "Automatic fullscreen enforcement with instant violation warning overlays",
      "Sub-second tab switch, alt-tab, and window blur event detection",
      "Context menu, right-click, copy/paste, and DevTools inspection blocking",
      "Live candidate heartbeat showing Online / Disconnected / Flagged states",
      "Real-time WebSocket stream alerting faculty with violation timestamps",
      "Configurable strike thresholds with optional automatic submission on violation cap",
    ],
    workflowSteps: [
      {
        title: "Enable Integrity Rules",
        detail: "Choose strictness thresholds (max tab switches, fullscreen required) per test.",
      },
      {
        title: "Live Telemetry Collection",
        detail: "Every focus shift or restricted shortcut logs an audited timestamp event.",
      },
      {
        title: "Real-Time Faculty Intervention",
        detail: "Supervisors inspect live status grids and violation histories during the exam.",
      },
    ],
    metrics: [
      { label: "Alert Latency", value: "Real-Time WS" },
      { label: "Browser Plugins", value: "None Required" },
      { label: "Audit Trail", value: "Timestamped Logs" },
    ],
    primaryLabelLoggedOut: "Sign In as Faculty for Proctoring",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Faculty Monitoring",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  gradebook: {
    key: "gradebook",
    badge: "Evaluation & Analytics",
    title: "Automated Gradebook & Topic Mastery Analytics",
    subtitle: "Instant objective grading, AI-assisted subjective review, rank sheets, and clean exports.",
    overview:
      "Eliminate manual tallying. As soon as an exam closes, Testora Quiz computes net scores with negative marking, generates class rank and percentile distributions, reveals topic-level weak spots, and gives instructors one-click CSV/Excel/PDF exports.",
    accent: "purple",
    icon: BarChart3,
    highlights: [
      "Instant objective scoring engine supporting positive weights & negative marking",
      "Topic-wise and difficulty-wise accuracy breakdowns for each candidate and batch",
      "Structured subjective answer review queue with manual mark overrides & AI guidance",
      "Automated rank tables, percentile curves, and pass/fail summaries",
      "1-click Excel, CSV, and branded PDF result exports for department records",
      "Instant student result visibility control (immediate or scheduled release)",
    ],
    workflowSteps: [
      {
        title: "Auto-Score Objective Items",
        detail: "MCQs and numerical responses grade instantaneously upon submission.",
      },
      {
        title: "Inspect Topic Heatmaps",
        detail: "See which syllabus topics scored lowest across the cohort for targeted revision.",
      },
      {
        title: "Export Final Gradebook",
        detail: "Download clean mark sheets in Excel or PDF, or trigger certificates automatically.",
      },
    ],
    metrics: [
      { label: "Objective Grading", value: "Instant" },
      { label: "Score Overrides", value: "Manual + Remarks" },
      { label: "Reports", value: "Excel / CSV / PDF" },
    ],
    primaryLabelLoggedOut: "Sign In to View Gradebook Tools",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Evaluation Gradebook",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "knowledge-base": {
    key: "knowledge-base",
    badge: "Creator Workflow • Step 01",
    title: "Knowledge Base & Multi-Format Source Ingestion",
    subtitle: "Upload syllabus PDFs, Word documents, lecture notes, or raw topics.",
    overview:
      "Start exam creation from your actual course material instead of generic internet trivia. Upload lecture slides, PDF handouts, or unit outlines so our parser chunks topics cleanly and grounds generated questions in your syllabus.",
    accent: "blue",
    icon: FileText,
    highlights: [
      "Direct extraction from PDF and Word (.docx) academic materials",
      "Plain-text topic and sub-topic input support for quick quiz drafts",
      "Preserves mathematical formulas, definitions, and unit boundaries",
      "Prevents off-syllabus hallucinations with context-anchored generation",
    ],
    workflowSteps: [
      { title: "Upload Course Material", detail: "Drop your syllabus PDF, lecture notes, or paste text directly." },
      { title: "Automatic Section Parsing", detail: "Key concepts, headings, and subtopics are indexed automatically." },
      { title: "Send to AI Blueprint", detail: "Select target units to synthesize balanced assessments." },
    ],
    metrics: [
      { label: "Supported Inputs", value: "PDF / DOCX / Text" },
      { label: "Grounding", value: "Syllabus Anchored" },
      { label: "Prep Effort", value: "< 1 Minute" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Try Step 01",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Instructor Studio",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "ai-blueprint": {
    key: "ai-blueprint",
    badge: "Creator Workflow • Step 02",
    title: "AI Blueprint & Cognitive Difficulty Controls",
    subtitle: "Configure Easy, Medium, Hard ratios alongside Bloom's taxonomy depth.",
    overview:
      "Shape your exam blueprint precisely before generating a single question. Control exact counts of MCQs vs. descriptive prompts, set difficulty percentages, and tailor questions for practice drills or rigorous final semester evaluations.",
    accent: "blue",
    icon: Sparkles,
    highlights: [
      "Exact question count control per difficulty tier (Easy / Medium / Hard)",
      "Supports conceptual recall, applied problem solving, and case analysis questions",
      "Customizable marks per question and optional negative marking rules",
      "Fast regeneration of individual questions without losing the whole paper",
    ],
    workflowSteps: [
      { title: "Define Paper Blueprint", detail: "Pick total questions, types, and difficulty distribution." },
      { title: "Synthesize Balanced Set", detail: "AI builds distinct non-overlapping questions matching your blueprint." },
      { title: "Review Answer Keys", detail: "Every generated item includes verified answers and explanations." },
    ],
    metrics: [
      { label: "Difficulty Control", value: "3 Tiers" },
      { label: "Question Mix", value: "MCQ + Descriptive" },
      { label: "Explanations", value: "Auto-Included" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Try AI Blueprint",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open AI Question Generator",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "question-editor": {
    key: "question-editor",
    badge: "Creator Workflow • Step 03",
    title: "Unified Question Editor & Bank Management",
    subtitle: "Inspect, edit, reorder, and customize every question and grading rule.",
    overview:
      "Have 100% editorial authority over AI-generated or manually authored questions. Tweak wording, edit distractors, attach marks or negative marking penalties, add explanations, and save reusable sets into your institutional question bank.",
    accent: "blue",
    icon: Sliders,
    highlights: [
      "Inline rich editing for question stems, options, correct answers, and explanations",
      "Reorder questions or enable per-candidate question & option shuffling",
      "Assign variable marks or negative deductions per question",
      "Combine AI drafts with manual questions in the same assessment",
    ],
    workflowSteps: [
      { title: "Inspect Draft Bank", detail: "Review every question side-by-side with its answer explanation." },
      { title: "Customize Marks & Order", detail: "Set section scoring weights and randomization preferences." },
      { title: "Save or Preview", detail: "Preview the exact candidate view before scheduling live access." },
    ],
    metrics: [
      { label: "Editing Control", value: "Full Override" },
      { label: "Randomization", value: "Questions + Options" },
      { label: "Marking", value: "+/- Weights" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Open Editor",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Question Editor",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  scheduling: {
    key: "scheduling",
    badge: "Creator Workflow • Step 04",
    title: "Passcode Generation, Access Windows & Publishing",
    subtitle: "Publish live with timed windows, attempt caps, and instant sharing.",
    overview:
      "Control exactly when and how candidates enter your exam. Set start and expiry timestamps, enforce strict test duration timers, generate a unique short passcode or shareable invite link, and control result visibility.",
    accent: "blue",
    icon: Layers,
    highlights: [
      "Auto-generated unique 6-character exam passcode & shareable entry link",
      "Scheduled start/end date windows with server-enforced cutoffs",
      "Configurable attempt limits per student and instant scorecard release toggle",
      "Publish directly without extra infrastructure or server setup",
    ],
    workflowSteps: [
      { title: "Set Timing & Access Window", detail: "Configure test duration, open/close window, and strike caps." },
      { title: "Generate Passcode", detail: "Receive a unique exam code to copy or send to students." },
      { title: "Track Live Participation", detail: "Monitor active attempts and completions in real time." },
    ],
    metrics: [
      { label: "Entry Token", value: "Unique Passcode" },
      { label: "Window Control", value: "Start / Expiry" },
      { label: "Attempt Caps", value: "Configurable" },
    ],
    primaryLabelLoggedOut: "Sign In to Schedule an Exam",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Exam Scheduler",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  gateway: {
    key: "gateway",
    badge: "Candidate Flow • Step 01",
    title: "1-Click Exam Gateway & Passcode Verification",
    subtitle: "Enter assigned exam passcode, review test rules, and launch cleanly.",
    overview:
      "Students don't struggle with buried menus. Whether arriving from their Student Dashboard or the homepage's 'Enter Exam Code' modal, a single validated passcode displays clear rules, total marks, and duration before starting the clock.",
    accent: "emerald",
    icon: Zap,
    highlights: [
      "Direct 6-character passcode verification from dashboard or homepage",
      "Pre-exam instruction checklist showing duration, marking scheme, and proctor rules",
      "Clean compatibility check before timer starts",
      "Fast loading tailored for campus Wi-Fi and mobile data",
    ],
    workflowSteps: [
      { title: "Enter Valid Passcode", detail: "Type the assessment code provided by your instructor." },
      { title: "Confirm Instructions", detail: "Review question count, negative marking, and time allowance." },
      { title: "Begin Timed Session", detail: "Fullscreen workspace activates cleanly with synced server time." },
    ],
    metrics: [
      { label: "Join Steps", value: "1 Passcode" },
      { label: "Pre-Check", value: "Rules Summary" },
      { label: "Timer Start", value: "On Confirm" },
    ],
    primaryLabelLoggedOut: "Sign In as Student to Join Exam",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student",
    primaryLabelLoggedIn: "Open Student Gateway",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "dual-sync": {
    key: "dual-sync",
    badge: "Candidate Flow • Step 02",
    title: "Dual-Layer Server + Local Autosave Engine",
    subtitle: "Every click and answer persists to both local storage and backend DB.",
    overview:
      "Never lose work because of an accidental refresh or temporary Wi-Fi drop. Each time a student selects or edits an answer, Testora Quiz checkpoints it immediately in browser storage and syncs asynchronously to the backend database.",
    accent: "emerald",
    icon: Database,
    highlights: [
      "Instant optimistic local storage write on every option click or subjective keystroke",
      "Continuous background sync to server persistence layer",
      "Automatic session recovery if browser reloads mid-exam",
      "Clear saved-state indicator reassuring candidates throughout the test",
    ],
    workflowSteps: [
      { title: "Select or Type Answer", detail: "Response saves locally in milliseconds without UI lag." },
      { title: "Sync to Server", detail: "Background heartbeat persists progress securely to your session." },
      { title: "Seamless Recovery", detail: "Reopening the exam restores answered items and remaining server time." },
    ],
    metrics: [
      { label: "Persistence", value: "Local + Backend" },
      { label: "Crash Recovery", value: "Automatic" },
      { label: "UI Lag", value: "Zero" },
    ],
    primaryLabelLoggedOut: "Sign In to Explore Student Exam Player",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student",
    primaryLabelLoggedIn: "Open Student Portal",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "scientific-toolset": {
    key: "scientific-toolset",
    badge: "Candidate Flow • Step 03",
    title: "Color-Coded Palette & Built-In Exam Toolkit",
    subtitle: "Integrated scientific calculator, review markers, and instant question jumps.",
    overview:
      "Designed around official competitive CBT exam interfaces. Candidates can flag questions for later review, track unanswered questions via an interactive color palette, and compute trigonometric or logarithmic values inside an embedded scientific calculator.",
    accent: "emerald",
    icon: Sliders,
    highlights: [
      "Color-coded status grid: Answered (green), Marked for Review (amber), Skipped",
      "Built-in scientific calculator overlay without switching browser tabs",
      "1-click jump between any question or section",
      "Works smoothly on both laptop screens and mobile viewports",
    ],
    workflowSteps: [
      { title: "Use Question Palette", detail: "Filter or jump directly to skipped or flagged questions." },
      { title: "Open Built-In Calculator", detail: "Evaluate formulas inside the exam window without triggering tab violations." },
      { title: "Clear Flagged Items", detail: "Verify every section is complete before final submission." },
    ],
    metrics: [
      { label: "Calculator", value: "In-Window Safe" },
      { label: "Palette", value: "4 Status States" },
      { label: "Tab Safety", value: "No Tab Switch" },
    ],
    primaryLabelLoggedOut: "Sign In to Explore Student Toolkit",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student",
    primaryLabelLoggedIn: "Open Student Portal",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "atomic-submit": {
    key: "atomic-submit",
    badge: "Candidate Flow • Step 04",
    title: "Atomic Submission & Server-Enforced Expiry",
    subtitle: "Server timestamps validate expiry and guarantee clean finalization.",
    overview:
      "When time reaches 00:00 or a candidate clicks Submit, an atomic transaction locks the submission, verifies server-side deadlines, triggers objective auto-grading, and prevents duplicate or late tampering.",
    accent: "emerald",
    icon: CheckSquare,
    highlights: [
      "Authoritative server clock prevents local device clock manipulation",
      "Automatic submission safeguard if countdown expires before manual click",
      "Idempotent transaction prevents duplicate or corrupted submissions",
      "Instant completion confirmation receipt with attempt timestamp",
    ],
    workflowSteps: [
      { title: "Pre-Submit Summary", detail: "Candidate sees counts of answered, unanswered, and flagged questions." },
      { title: "Atomic Lock", detail: "Server stamps submission time and locks further modifications." },
      { title: "Instant Result Trigger", detail: "Objective items score automatically right after lock." },
    ],
    metrics: [
      { label: "Clock Authority", value: "Server UTC" },
      { label: "Auto-Submit", value: "At 00:00" },
      { label: "Receipt", value: "Timestamped" },
    ],
    primaryLabelLoggedOut: "Sign In to Explore Candidate Portal",
    primaryHrefLoggedOut: "/login?role=student&redirect=/dashboard/student",
    primaryLabelLoggedIn: "Open Student Portal",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "fullscreen-lockdown": {
    key: "fullscreen-lockdown",
    badge: "Proctor Security • Control 01",
    title: "Fullscreen Lockdown Enforcement",
    subtitle: "Forces active fullscreen presentation throughout the exam attempt.",
    overview:
      "Keeps candidates inside a dedicated fullscreen test viewport during live proctored exams. If a candidate presses Escape or exits fullscreen, the interface pauses, logs a timestamped integrity event, and prompts immediate re-entry.",
    accent: "rose",
    icon: Lock,
    highlights: [
      "Locks candidate viewport to fullscreen upon exam start",
      "Detects Escape key or split-screen exit immediately",
      "Records fullscreen exit durations and strike counts on instructor ledger",
      "Zero external browser extension installation needed",
    ],
    workflowSteps: [
      { title: "Require Fullscreen", detail: "Toggle strict fullscreen mode when configuring your assessment." },
      { title: "Warn on Exit", detail: "Any exit triggers a visible warning banner and violation increment." },
      { title: "Sync to Faculty Grid", detail: "Supervisor sees the warning immediately in live monitor." },
    ],
    metrics: [
      { label: "Extension Needed", value: "Zero" },
      { label: "Exit Detection", value: "Immediate" },
      { label: "Logging", value: "Timestamped" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher for Proctor Settings",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Teacher Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "tab-switch-tracker": {
    key: "tab-switch-tracker",
    badge: "Proctor Security • Control 02",
    title: "Tab-Switch & Window Focus Violation Tracker",
    subtitle: "Detects browser tab switches, minimize actions, and background app shifts.",
    overview:
      "Continuously monitors browser visibility and window blur events. Switching to another tab, opening messaging apps, or minimizing the window logs an instant violation against the candidate's attempt and warns before auto-submit.",
    accent: "rose",
    icon: ShieldCheck,
    highlights: [
      "Tracks Page Visibility API & focus-loss transitions accurately",
      "Displays live remaining strike count to keep students accountable",
      "Supports configurable maximum violation limit before auto-submit",
      "Audit summary displays exact violation timestamps per student",
    ],
    workflowSteps: [
      { title: "Detect Focus Loss", detail: "Visibility/blur event fires immediately if student leaves test tab." },
      { title: "Increment Strike Counter", detail: "Candidate receives clear strike warning (e.g., Strike 1 of 3)." },
      { title: "Enforce Threshold", detail: "Exceeding allowed limit triggers configured faculty action or auto-submit." },
    ],
    metrics: [
      { label: "Detection API", value: "Focus + Visibility" },
      { label: "Strike Caps", value: "Configurable" },
      { label: "Teacher Alert", value: "Live" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Configure Strikes",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Teacher Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "devtools-block": {
    key: "devtools-block",
    badge: "Proctor Security • Control 03",
    title: "Clipboard, Right-Click & DevTools Shortcut Blocking",
    subtitle: "Disables copy/paste, context menu inspection, and developer hotkeys.",
    overview:
      "Hardens the exam DOM against casual copying and question scraping. Blocks text selection copying, right-click inspect menus, print shortcuts, and DevTools hotkeys across Windows and macOS browsers.",
    accent: "rose",
    icon: Lock,
    highlights: [
      "Intercepts copy, cut, paste, and context menu triggers during live exams",
      "Blocks common Inspect Element / DevTools key combinations (F12, Ctrl+Shift+I)",
      "Prevents effortless question bank scraping into AI chatbots",
      "Leaves normal campus navigation cleanly restored once exam finishes",
    ],
    workflowSteps: [
      { title: "Activate Exam Guard", detail: "Guards attach automatically while an active proctored exam is open." },
      { title: "Intercept Restricted Keys", detail: "Blocked actions trigger subtle integrity notices without losing work." },
      { title: "Clean Release", detail: "Guards detach immediately upon submission." },
    ],
    metrics: [
      { label: "Clipboard Lock", value: "Copy / Paste Blocked" },
      { label: "Hotkeys", value: "Inspect / Print Blocked" },
      { label: "Impact", value: "Zero UI Latency" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Enable Exam Guard",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Teacher Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "websocket-broadcast": {
    key: "websocket-broadcast",
    badge: "Proctor Security • Control 04",
    title: "Live WebSocket Telemetry & Faculty Broadcast",
    subtitle: "Watch active candidates, strike states, and completion heartbeats live.",
    overview:
      "Instructors never wait until after an exam to spot irregularities. Connected via live WebSockets, the Teacher Monitor shows active candidate cards, live progress counters, connection heartbeats, and instant violation alerts.",
    accent: "rose",
    icon: Radio,
    highlights: [
      "Bi-directional WebSocket channel updating teacher monitoring view live",
      "Candidate status indicators: In Progress, Warning Flagged, Disconnected, Submitted",
      "Track real-time question progress without disrupting student testing",
      "Supports live invigilation of large cohorts from any browser",
    ],
    workflowSteps: [
      { title: "Open Live Monitor", detail: "Launch the Live Proctor tab inside your published test." },
      { title: "Watch Heartbeats & Strikes", detail: "Every candidate status and violation appears dynamically." },
      { title: "Audit Post-Exam Log", detail: "Full telemetry history stays attached to submission records." },
    ],
    metrics: [
      { label: "Protocol", value: "Live WebSocket" },
      { label: "Visibility", value: "Per-Candidate" },
      { label: "History", value: "Saved with Attempt" },
    ],
    primaryLabelLoggedOut: "Sign In as Faculty to View Live Monitor",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Live Monitor",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "objective-scoring": {
    key: "objective-scoring",
    badge: "Evaluation Pipeline • Stage 01",
    title: "Instant Objective & Negative Marking Engine",
    subtitle: "Deterministic zero-delay scoring across MCQs, MSQs, and numericals.",
    overview:
      "Immediately calculates exact scores using your configured positive weights, partial rules, and negative marking ratios. Results stay auditable and consistent across thousands of simultaneous submissions.",
    accent: "purple",
    icon: CheckCircle2,
    highlights: [
      "Sub-second automated evaluation upon candidate submission",
      "Supports negative marking deductions and custom question weights",
      "Generates right / wrong / unattempted tallies cleanly",
      "Eliminates human grading calculation errors",
    ],
    workflowSteps: [
      { title: "Define Scoring Rules", detail: "Set positive marks and negative deductions when authoring." },
      { title: "Auto-Grade on Submit", detail: "Backend computes authoritative totals securely." },
      { title: "Publish or Hold Results", detail: "Show scores immediately or release after batch review." },
    ],
    metrics: [
      { label: "Speed", value: "Instant" },
      { label: "Negative Marking", value: "Supported" },
      { label: "Accuracy", value: "100% Deterministic" },
    ],
    primaryLabelLoggedOut: "Sign In as Faculty to Try Auto-Grading",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Gradebook",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "topic-heatmaps": {
    key: "topic-heatmaps",
    badge: "Evaluation Pipeline • Stage 02",
    title: "Topic Mastery Heatmaps & Cohort Analytics",
    subtitle: "Pinpoint strong units, common misconceptions, and question-level accuracy.",
    overview:
      "Turn raw exam scores into actionable academic insights. View cohort accuracy distribution, identify high-miss questions needing classroom review, and compare student percentiles effortlessly.",
    accent: "purple",
    icon: BarChart3,
    highlights: [
      "Aggregate accuracy metrics per question and topic across the batch",
      "Identifies high-difficulty or commonly misunderstood concepts quickly",
      "Automated class average, top score, rank, and percentile computation",
      "Helps faculty tune remedial sessions & NAAC/NBA outcome tracking",
    ],
    workflowSteps: [
      { title: "Collect Cohort Attempts", detail: "Submissions populate topic and score metrics automatically." },
      { title: "Inspect Item Accuracy", detail: "Spot questions where cohort accuracy drops below expectations." },
      { title: "Share Student Breakdown", detail: "Students view their personal accuracy strengths and focus areas." },
    ],
    metrics: [
      { label: "Granularity", value: "Per-Question + Batch" },
      { label: "Metrics", value: "Rank / Percentile" },
      { label: "Outcome Mapping", value: "Accreditation Ready" },
    ],
    primaryLabelLoggedOut: "Sign In to Explore Analytics",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Analytics Dashboard",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "subjective-ai": {
    key: "subjective-ai",
    badge: "Evaluation Pipeline • Stage 03",
    title: "AI-Assisted Subjective Evaluation & Faculty Override",
    subtitle: "Accelerate written-answer review with model rubrics and manual control.",
    overview:
      "Blend AI efficiency with academic judgment. Descriptive and short-answer responses are evaluated against your rubric or reference answer with suggested marks and reasoning—while instructors keep final sign-off and manual score overrides.",
    accent: "purple",
    icon: Sparkles,
    highlights: [
      "Rubric-aware suggested scoring for short and long descriptive responses",
      "Concise evaluation feedback explaining where key points were covered or missed",
      "1-click teacher manual mark adjustment and personalized remark notes",
      "Unified score calculation combining objective + finalized subjective totals",
    ],
    workflowSteps: [
      { title: "Attach Reference Answer", detail: "Add key rubric points when creating subjective questions." },
      { title: "Run Assisted Evaluation", detail: "Review suggested scores and rationale side-by-side with student text." },
      { title: "Finalize & Approve", detail: "Adjust any mark manually before releasing final scorecards." },
    ],
    metrics: [
      { label: "Human Control", value: "Full Override" },
      { label: "Time Saved", value: "Up to 70%" },
      { label: "Feedback", value: "Rubric-Aligned" },
    ],
    primaryLabelLoggedOut: "Sign In as Faculty to Try Subjective Review",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Subjective Grading",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
  "export-pdf": {
    key: "export-pdf",
    badge: "Evaluation Pipeline • Stage 04",
    title: "One-Click Excel, CSV & PDF Result Exports",
    subtitle: "Clean departmental mark sheets, scorecards, and certificate triggers.",
    overview:
      "Move assessment outcomes seamlessly into university registers or accreditation binders. Export filtered candidate rosters, question-level marks, timestamps, and violation counts in clean spreadsheet or printable PDF formats.",
    accent: "purple",
    icon: FileText,
    highlights: [
      "Download formatted CSV / Excel gradebooks ready for institutional ERP import",
      "Generate clean printable PDF candidate scorecards and batch result lists",
      "Includes integrity flags, attempt duration, rank, and percentage columns",
      "Connects directly with certificate generation for qualifying students",
    ],
    workflowSteps: [
      { title: "Open Test Results", detail: "Select any completed exam in your Instructor Dashboard." },
      { title: "Choose Export Format", detail: "Pick Excel/CSV for data analysis or PDF for print archives." },
      { title: "Trigger Credentials", detail: "Optionally issue verified certificates directly from the results view." },
    ],
    metrics: [
      { label: "Formats", value: "CSV / Excel / PDF" },
      { label: "Audit Fields", value: "Score + Flags + Time" },
      { label: "Certificates", value: "Integrated" },
    ],
    primaryLabelLoggedOut: "Sign In as Teacher to Export Reports",
    primaryHrefLoggedOut: "/login?role=teacher&redirect=/dashboard/teacher",
    primaryLabelLoggedIn: "Open Reports & Exports",
    primaryHrefLoggedInTeacher: "/dashboard/teacher",
    primaryHrefLoggedInStudent: "/dashboard/student",
  },
};

const ACCENT_STYLES: Record<
  FeatureDetailSpec["accent"],
  {
    pillBg: string;
    pillText: string;
    pillBorder: string;
    iconBg: string;
    iconText: string;
    buttonBg: string;
    stepBg: string;
    stepText: string;
    metricBorder: string;
  }
> = {
  blue: {
    pillBg: "bg-blue-50 dark:bg-blue-950/70",
    pillText: "text-blue-700 dark:text-blue-300",
    pillBorder: "border-blue-200 dark:border-blue-700/60",
    iconBg: "bg-blue-600",
    iconText: "text-white",
    buttonBg: "bg-[#0066FF] hover:bg-blue-700 shadow-blue-600/25",
    stepBg: "bg-blue-100 dark:bg-blue-900/60",
    stepText: "text-blue-700 dark:text-blue-300",
    metricBorder: "border-blue-100 dark:border-blue-900/50",
  },
  emerald: {
    pillBg: "bg-emerald-50 dark:bg-emerald-950/70",
    pillText: "text-emerald-700 dark:text-emerald-300",
    pillBorder: "border-emerald-200 dark:border-emerald-700/60",
    iconBg: "bg-emerald-600",
    iconText: "text-white",
    buttonBg: "bg-emerald-600 hover:bg-emerald-700 shadow-emerald-600/25",
    stepBg: "bg-emerald-100 dark:bg-emerald-900/60",
    stepText: "text-emerald-700 dark:text-emerald-300",
    metricBorder: "border-emerald-100 dark:border-emerald-900/50",
  },
  purple: {
    pillBg: "bg-purple-50 dark:bg-purple-950/70",
    pillText: "text-purple-700 dark:text-purple-300",
    pillBorder: "border-purple-200 dark:border-purple-700/60",
    iconBg: "bg-purple-600",
    iconText: "text-white",
    buttonBg: "bg-purple-600 hover:bg-purple-700 shadow-purple-600/25",
    stepBg: "bg-purple-100 dark:bg-purple-900/60",
    stepText: "text-purple-700 dark:text-purple-300",
    metricBorder: "border-purple-100 dark:border-purple-900/50",
  },
  orange: {
    pillBg: "bg-orange-50 dark:bg-orange-950/70",
    pillText: "text-orange-700 dark:text-orange-300",
    pillBorder: "border-orange-200 dark:border-orange-700/60",
    iconBg: "bg-gradient-to-br from-orange-500 to-amber-600",
    iconText: "text-white",
    buttonBg: "bg-gradient-to-r from-orange-600 to-amber-600 hover:from-orange-700 hover:to-amber-700 shadow-orange-600/25",
    stepBg: "bg-orange-100 dark:bg-orange-900/60",
    stepText: "text-orange-700 dark:text-orange-300",
    metricBorder: "border-orange-100 dark:border-orange-900/50",
  },
  rose: {
    pillBg: "bg-rose-50 dark:bg-rose-950/70",
    pillText: "text-rose-700 dark:text-rose-300",
    pillBorder: "border-rose-200 dark:border-rose-700/60",
    iconBg: "bg-rose-600",
    iconText: "text-white",
    buttonBg: "bg-rose-600 hover:bg-rose-700 shadow-rose-600/25",
    stepBg: "bg-rose-100 dark:bg-rose-900/60",
    stepText: "text-rose-700 dark:text-rose-300",
    metricBorder: "border-rose-100 dark:border-rose-900/50",
  },
};

interface PublicMockPreview {
  id: string | number;
  title: string;
  company_name?: string;
  difficulty?: string;
  question_count?: number;
  duration_minutes?: number;
  credit_cost?: number;
}

interface FeatureInfoModalProps {
  featureKey: FeatureInfoKey | null;
  onClose: () => void;
  isLoggedIn?: boolean;
  userRole?: string | null;
  onOpenExamCodeModal?: () => void;
}

export default function FeatureInfoModal({
  featureKey,
  onClose,
  isLoggedIn = false,
  userRole = null,
  onOpenExamCodeModal,
}: FeatureInfoModalProps) {
  const [liveMocks, setLiveMocks] = useState<PublicMockPreview[]>([]);
  const [totalLiveMocks, setTotalLiveMocks] = useState<number | null>(null);
  const [loadingMocks, setLoadingMocks] = useState(false);

  useEffect(() => {
    if (!featureKey) return;
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", handleKeyDown);
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", handleKeyDown);
      document.body.style.overflow = prevOverflow;
    };
  }, [featureKey, onClose]);

  useEffect(() => {
    if (featureKey !== "mock-tests") return;
    let cancelled = false;
    setLoadingMocks(true);
    apiFetch("/mock-tests")
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (cancelled || !data) return;
        const items: PublicMockPreview[] = Array.isArray(data)
          ? data
          : Array.isArray(data.items)
          ? data.items
          : Array.isArray(data.mock_tests)
          ? data.mock_tests
          : [];
        setTotalLiveMocks(items.length);
        setLiveMocks(items.slice(0, 4));
      })
      .catch(() => {
        // Keep static catalog details gracefully if network request fails
      })
      .finally(() => {
        if (!cancelled) setLoadingMocks(false);
      });
    return () => {
      cancelled = true;
    };
  }, [featureKey]);

  if (!featureKey) return null;
  const spec = FEATURE_CATALOG[featureKey];
  if (!spec) return null;

  const style = ACCENT_STYLES[spec.accent];
  const Icon = spec.icon;

  const isPublicSignedIn = Boolean(isLoggedIn && (userRole === "teacher" || userRole === "student"));
  const primaryHref = isPublicSignedIn
    ? userRole === "teacher"
      ? spec.primaryHrefLoggedInTeacher
      : spec.primaryHrefLoggedInStudent
    : spec.primaryHrefLoggedOut;
  const primaryLabel = isPublicSignedIn ? spec.primaryLabelLoggedIn : spec.primaryLabelLoggedOut;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-5 bg-slate-950/65 backdrop-blur-sm animate-in fade-in duration-150"
      role="dialog"
      aria-modal="true"
      aria-labelledby="feature-info-modal-title"
      onClick={onClose}
    >
      <div
        className="w-full max-w-2xl max-h-[90dvh] flex flex-col rounded-2xl sm:rounded-3xl bg-white dark:bg-[#0D1830] border border-slate-200 dark:border-slate-700/80 shadow-2xl overflow-hidden animate-in zoom-in-95 duration-200"
        onClick={(e) => e.stopPropagation()}
      >
        {/* Top Modal Header */}
        <div className="flex items-start justify-between gap-3 px-5 sm:px-6 pt-5 pb-4 border-b border-slate-100 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-900/50 shrink-0">
          <div className="flex items-start gap-3.5 min-w-0">
            <div className={`w-10 h-10 sm:w-11 sm:h-11 rounded-xl sm:rounded-2xl ${style.iconBg} ${style.iconText} flex items-center justify-center shrink-0 shadow-md`}>
              <Icon className="w-5 h-5" />
            </div>
            <div className="min-w-0 space-y-1">
              <div className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] sm:text-[11px] font-bold border ${style.pillBg} ${style.pillText} ${style.pillBorder}`}>
                <Sparkles className="w-3 h-3 shrink-0" />
                <span>{spec.badge}</span>
              </div>
              <h3
                id="feature-info-modal-title"
                className="text-base sm:text-xl font-black text-slate-900 dark:text-white tracking-tight leading-snug"
              >
                {spec.title}
              </h3>
              <p className="text-xs sm:text-[13px] text-slate-600 dark:text-slate-300 leading-relaxed">
                {spec.subtitle}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={onClose}
            aria-label="Close feature details"
            className="p-2 rounded-xl text-slate-400 hover:text-slate-700 dark:hover:text-white hover:bg-slate-200/70 dark:hover:bg-slate-800 transition-colors cursor-pointer shrink-0"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Scrollable Body */}
        <div className="flex-1 overflow-y-auto px-5 sm:px-6 py-5 space-y-5">
          {/* Overview */}
          <div className="rounded-2xl bg-slate-50 dark:bg-slate-900/60 border border-slate-200/80 dark:border-slate-800 p-4">
            <div className="text-[11px] font-bold uppercase tracking-wider text-slate-400 dark:text-slate-500 mb-1.5">
              How This Feature Works
            </div>
            <p className="text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed">
              {spec.overview}
            </p>
          </div>

          {/* Live Public Mock Tests Preview (Only for mock-tests when public catalog loads) */}
          {featureKey === "mock-tests" && (loadingMocks || liveMocks.length > 0) && (
            <div className="rounded-2xl bg-blue-50/60 dark:bg-blue-950/25 border border-blue-200/80 dark:border-blue-800/60 p-4 space-y-2.5">
              <div className="flex items-center justify-between gap-2">
                <div className="text-xs font-extrabold text-blue-900 dark:text-blue-200 flex items-center gap-1.5">
                  <GraduationCap className="w-4 h-4 text-blue-600 dark:text-blue-400" />
                  <span>Available Public Mock Tests Preview</span>
                </div>
                {totalLiveMocks !== null && (
                  <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/70 text-blue-700 dark:text-blue-300">
                    {totalLiveMocks} Live Catalog Item{totalLiveMocks === 1 ? "" : "s"}
                  </span>
                )}
              </div>
              {loadingMocks ? (
                <div className="text-xs text-slate-500 dark:text-slate-400">Loading public mock test catalog...</div>
              ) : (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  {liveMocks.map((m) => (
                    <div
                      key={String(m.id)}
                      className="rounded-xl bg-white dark:bg-slate-900/90 border border-blue-100 dark:border-slate-700/80 p-2.5 flex flex-col justify-between gap-1"
                    >
                      <div className="text-xs font-bold text-slate-900 dark:text-white line-clamp-1">
                        {m.title}
                      </div>
                      <div className="flex items-center justify-between gap-2 text-[10px] text-slate-500 dark:text-slate-400 font-medium">
                        <span className="truncate">{m.company_name || m.difficulty || "Practice Series"}</span>
                        <span className="shrink-0 font-bold text-emerald-600 dark:text-emerald-400">
                          {m.credit_cost && m.credit_cost > 0 ? `${m.credit_cost} Credits` : "Free Practice"}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {/* Specs Strip */}
          <div className="grid grid-cols-3 gap-2.5">
            {spec.metrics.map((metric) => (
              <div
                key={metric.label}
                className={`rounded-xl bg-white dark:bg-slate-900/80 border ${style.metricBorder} p-3 text-center`}
              >
                <div className="text-[10px] font-semibold uppercase tracking-wide text-slate-400 dark:text-slate-500">
                  {metric.label}
                </div>
                <div className="text-xs sm:text-sm font-black text-slate-900 dark:text-white mt-0.5 truncate">
                  {metric.value}
                </div>
              </div>
            ))}
          </div>

          {/* Key Capabilities */}
          <div className="space-y-2.5">
            <h4 className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white">
              Included Capabilities
            </h4>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
              {spec.highlights.map((item) => (
                <div
                  key={item}
                  className="flex items-start gap-2 rounded-xl bg-slate-50/90 dark:bg-slate-900/50 border border-slate-200/70 dark:border-slate-800 p-2.5 text-xs text-slate-700 dark:text-slate-200 leading-snug"
                >
                  <CheckCircle2 className="w-4 h-4 text-emerald-500 shrink-0 mt-0.5" />
                  <span>{item}</span>
                </div>
              ))}
            </div>
          </div>

          {/* 3-Step Usage Flow */}
          <div className="space-y-2.5">
            <h4 className="text-xs sm:text-sm font-extrabold text-slate-900 dark:text-white">
              Quick 3-Step Workflow
            </h4>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
              {spec.workflowSteps.map((ws, idx) => (
                <div
                  key={ws.title}
                  className="rounded-xl bg-white dark:bg-slate-900/70 border border-slate-200/80 dark:border-slate-800 p-3 space-y-1.5"
                >
                  <div className="flex items-center gap-2">
                    <span className={`w-5 h-5 rounded-full ${style.stepBg} ${style.stepText} font-mono font-bold text-[11px] flex items-center justify-center shrink-0`}>
                      {idx + 1}
                    </span>
                    <span className="text-xs font-bold text-slate-900 dark:text-white leading-tight">
                      {ws.title}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-500 dark:text-slate-400 leading-relaxed">
                    {ws.detail}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Sticky Modal Footer */}
        <div className="px-5 sm:px-6 py-4 border-t border-slate-100 dark:border-slate-800 bg-slate-50/80 dark:bg-slate-900/70 flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-2.5 shrink-0">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 text-xs font-bold transition-colors cursor-pointer"
          >
            Back to Homepage
          </button>

          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2">
            {spec.secondaryLink && (
              <Link
                href={spec.secondaryLink.href}
                onClick={onClose}
                className="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-xl bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 text-xs font-bold transition-colors"
              >
                <QrCode className="w-3.5 h-3.5 text-emerald-600 dark:text-emerald-400" />
                <span>{spec.secondaryLink.label}</span>
              </Link>
            )}

            {featureKey === "student-portal" && onOpenExamCodeModal && !isPublicSignedIn && (
              <button
                type="button"
                onClick={() => {
                  onClose();
                  onOpenExamCodeModal();
                }}
                className="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-xl bg-white dark:bg-slate-800 border border-emerald-300 dark:border-emerald-700 text-emerald-700 dark:text-emerald-300 hover:bg-emerald-50 dark:hover:bg-emerald-950/40 text-xs font-bold transition-colors cursor-pointer"
              >
                <span>Enter Exam Code</span>
              </button>
            )}

            <Link
              href={primaryHref}
              onClick={onClose}
              className={`inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-xl text-white text-xs sm:text-sm font-extrabold shadow-md transition-all ${style.buttonBg}`}
            >
              <span>{primaryLabel}</span>
              <ArrowRight className="w-4 h-4 shrink-0" />
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
