"use client";

import React from "react";
import {
  Users,
  GraduationCap,
  Landmark,
  FileText,
  CheckCircle2,
  Activity,
  Sparkles,
  Database,
} from "lucide-react";

export interface PlatformStats {
  registered_students?: number;
  registered_teachers?: number;
  institutions_onboarded?: number;
  tests_created?: number;
  total_test_attempts?: number;
  monthly_platform_activity?: number;
  is_launch_stage?: boolean;
  exams_created?: number;
  mock_tests_created?: number;
  // Backward-compatible keys
  active_users?: number;
  assessments_created?: number;
  submissions_evaluated?: number;
  institutions_active?: number;
}

interface PlatformActivitySectionProps {
  stats?: PlatformStats | null;
}

function formatExactStat(val: number): string {
  return new Intl.NumberFormat("en-IN").format(Math.max(0, Math.floor(val)));
}

export default function PlatformActivitySection({ stats }: PlatformActivitySectionProps) {
  const registeredStudents = stats?.registered_students ?? 0;
  const registeredTeachers = stats?.registered_teachers ?? 0;
  const institutionsOnboarded = stats?.institutions_onboarded ?? stats?.institutions_active ?? 0;
  const testsCreated = stats?.tests_created ?? stats?.assessments_created ?? 0;
  const totalAttempts = stats?.total_test_attempts ?? stats?.submissions_evaluated ?? 0;
  const monthlyActivity = stats?.monthly_platform_activity ?? 0;

  const isLoaded = Boolean(stats);
  const isLaunchStage =
    !isLoaded ||
    Boolean(stats?.is_launch_stage) ||
    (registeredStudents === 0 &&
      registeredTeachers === 0 &&
      testsCreated === 0 &&
      totalAttempts === 0);

  const metricCards = [
    {
      label: "Registered Students",
      value: registeredStudents,
      subtitle: "Verified learner accounts created on the platform",
      icon: GraduationCap,
      accent: "text-[#1E3A8A] dark:text-blue-300",
      iconBg: "bg-blue-50 dark:bg-blue-950/70 text-[#1E3A8A] dark:text-blue-400 border-blue-100 dark:border-blue-900/60",
    },
    {
      label: "Registered Teachers",
      value: registeredTeachers,
      subtitle: "Active faculty & assessment creators",
      icon: Users,
      accent: "text-[#2563EB] dark:text-sky-300",
      iconBg: "bg-sky-50 dark:bg-sky-950/70 text-[#2563EB] dark:text-sky-400 border-sky-100 dark:border-sky-900/60",
    },
    {
      label: "Institutions Onboarded",
      value: institutionsOnboarded,
      subtitle: "Schools, colleges & departments registered in DB",
      icon: Landmark,
      accent: "text-[#0F2454] dark:text-indigo-300",
      iconBg: "bg-indigo-50 dark:bg-indigo-950/70 text-indigo-700 dark:text-indigo-400 border-indigo-100 dark:border-indigo-900/60",
    },
    {
      label: "Tests Created",
      value: testsCreated,
      subtitle: "Assessments & practice series authored cleanly",
      icon: FileText,
      accent: "text-[#1E3A8A] dark:text-cyan-300",
      iconBg: "bg-cyan-50 dark:bg-cyan-950/70 text-cyan-700 dark:text-cyan-400 border-cyan-100 dark:border-cyan-900/60",
    },
    {
      label: "Total Test Attempts",
      value: totalAttempts,
      subtitle: "Candidate exam & mock test attempts recorded",
      icon: CheckCircle2,
      accent: "text-emerald-700 dark:text-emerald-300",
      iconBg: "bg-emerald-50 dark:bg-emerald-950/70 text-emerald-700 dark:text-emerald-400 border-emerald-100 dark:border-emerald-900/60",
    },
    {
      label: "Monthly Platform Activity",
      value: monthlyActivity,
      subtitle: "Signups, tests & attempts recorded in last 30 days",
      icon: Activity,
      accent: "text-[#1E3A8A] dark:text-blue-300",
      iconBg: "bg-slate-100 dark:bg-slate-800 text-[#1E3A8A] dark:text-blue-400 border-slate-200 dark:border-slate-700",
    },
  ];

  return (
    <section
      id="activity"
      className="relative overflow-hidden py-10 md:py-14 lg:py-16 bg-white dark:bg-[#080E1E] border-b border-slate-200/80 dark:border-slate-800/80 transition-colors"
    >
      <div className="relative z-10 w-full max-w-[1240px] mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
        {/* Section Header */}
        <div className="text-center max-w-2xl mx-auto space-y-3">
          <div className="inline-flex items-center gap-2 px-3.5 py-1 rounded-full bg-[#EFF6FF] dark:bg-blue-950/80 border border-blue-200 dark:border-blue-800 text-[#1E3A8A] dark:text-blue-300 text-xs font-semibold shadow-2xs">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse shrink-0" />
            <Database className="w-3.5 h-3.5" />
            <span>Live Database Platform Statistics</span>
          </div>

          <h2 className="text-2xl sm:text-3xl lg:text-[40px] font-black tracking-tight text-[#0B1B3D] dark:text-white leading-[1.2]">
            Transparent Real-Time{" "}
            <span className="text-[#2563EB] dark:text-[#38BDF8]">Platform Telemetry</span>
          </h2>

          <p className="text-xs sm:text-sm lg:text-base text-slate-600 dark:text-slate-400 max-w-xl mx-auto">
            Every counter below is calculated dynamically from verified database records with zero fabricated usage numbers.
          </p>
        </div>

        {/* Honest Launch-Stage Notice when real usage is 0 or newly launched */}
        {isLaunchStage && (
          <div className="max-w-3xl mx-auto rounded-2xl bg-gradient-to-r from-[#0B1B3D] to-[#1E3A8A] text-white p-4 sm:p-5 shadow-lg border border-blue-800/60 flex flex-col sm:flex-row items-start sm:items-center gap-3.5">
            <div className="w-10 h-10 rounded-xl bg-white/15 flex items-center justify-center shrink-0">
              <Sparkles className="w-5 h-5 text-blue-200" />
            </div>
            <div className="space-y-0.5 text-left">
              <div className="text-xs font-extrabold uppercase tracking-wider text-blue-200">
                Launch Stage • Production Architecture Ready
              </div>
              <p className="text-xs sm:text-sm text-blue-50/95 leading-relaxed">
                {isLoaded
                  ? "TestoraQuiz is in its initial onboarding release. Live database counters automatically reflect genuine student, educator, and campus activity as onboarding progresses."
                  : "Connecting to live database telemetry to load genuine platform counts..."}
              </p>
            </div>
          </div>
        )}

        {/* 6-Metric Enterprise Statistics Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5">
          {metricCards.map((card) => {
            const Icon = card.icon;
            return (
              <div
                key={card.label}
                className="group rounded-2xl bg-white dark:bg-[#0D1830] border border-slate-200 dark:border-slate-800 hover:border-[#2563EB]/50 dark:hover:border-blue-500/50 p-5 sm:p-6 shadow-xs hover:shadow-md transition-all duration-200 flex items-start gap-4"
              >
                <div
                  className={`w-12 h-12 rounded-2xl border flex items-center justify-center shrink-0 group-hover:scale-105 transition-transform ${card.iconBg}`}
                >
                  <Icon className="w-6 h-6" />
                </div>
                <div className="min-w-0 flex-1 space-y-1">
                  <div className={`text-3xl sm:text-4xl font-black tracking-tight leading-none ${card.accent}`}>
                    {isLoaded ? formatExactStat(card.value) : "—"}
                  </div>
                  <div className="text-sm font-bold text-[#0B1B3D] dark:text-white pt-1">
                    {card.label}
                  </div>
                  <p className="text-xs text-slate-500 dark:text-slate-400 leading-snug">
                    {card.subtitle}
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
