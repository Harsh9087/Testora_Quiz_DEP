"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import {
  LayoutDashboard,
  Users,
  Building2,
  FileSpreadsheet,
  Receipt,
  Ticket,
  ScrollText,
  Sliders,
  Activity,
  LogOut,
  ShieldCheck,
  LifeBuoy,
  MessageSquare,
  ChevronRight,
  Menu,
  X,
  Sparkles,
  ArrowLeft,
  Lock,
  Mail,
  Eye,
  EyeOff,
  AlertCircle,
  KeyRound,
  ArrowRight,
  CheckCircle2,
  Tag,
  Award,
  BookOpen,
  DollarSign,
  Database
} from "lucide-react";
import { useAuthStore } from "@/store/authStore";
import { apiFetch } from "@/lib/api";
import ThemeToggle from "@/components/ThemeToggle";
import OnboardingHost from "@/components/onboarding/OnboardingHost";
import TourLauncherButton from "@/components/onboarding/TourLauncherButton";

interface NavItem {
  name: string;
  href: string;
  icon: React.ComponentType<{ className?: string }>;
  badge?: string;
}

const navItems: NavItem[] = [
  { name: "Overview", href: "/admin", icon: LayoutDashboard },
  { name: "Billing & Invoices", href: "/admin/credits", icon: Receipt },
  { name: "Users", href: "/admin/users", icon: Users },
  { name: "Assessments", href: "/admin/exams", icon: FileSpreadsheet },
  { name: "Mock Tests", href: "/admin/mock-tests", icon: Award },
  { name: "Institutions", href: "/admin/institutions", icon: Building2 },
  { name: "Institutional Requests", href: "/admin/institutional-requests", icon: Building2 },
  { name: "Free Credit Requests", href: "/admin/credit-requests", icon: Sparkles },
  { name: "Certificates", href: "/admin/certificates", icon: Award },
  { name: "Study Materials", href: "/admin/study-materials", icon: BookOpen },
  { name: "Question Bank", href: "/admin/question-bank", icon: Database },
  { name: "Classrooms", href: "/admin/classrooms", icon: Users },
  { name: "Feedback", href: "/admin/feedback", icon: MessageSquare },
  { name: "Support", href: "/admin/support", icon: LifeBuoy },
  { name: "Showcase", href: "/admin/showcase", icon: DollarSign },
  { name: "Coupons", href: "/admin/coupons", icon: Ticket },
  { name: "Pricing Plans", href: "/admin/pricing-plans", icon: Tag },
  { name: "Audit Logs", href: "/admin/audit-logs", icon: ScrollText },
  { name: "Settings", href: "/admin/settings", icon: Sliders },
  { name: "System", href: "/admin/system", icon: Activity }
];

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const { token, role, fullName, logout, setAuth, syncFromStorage } = useAuthStore();
  const [mounted, setMounted] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  // Admin In-Page Gateway Form State
  const [adminEmail, setAdminEmail] = useState("");
  const [adminPassword, setAdminPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [adminLoading, setAdminLoading] = useState(false);
  const [adminError, setAdminError] = useState<string | null>(null);

  useEffect(() => {
    syncFromStorage();
    setMounted(true);
  }, [syncFromStorage]);

  useEffect(() => {
    setMobileOpen(false);
  }, [pathname]);

  useEffect(() => {
    if (!mobileOpen) return;
    const prevOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") setMobileOpen(false);
    };
    window.addEventListener("keydown", onKeyDown);
    return () => {
      document.body.style.overflow = prevOverflow;
      window.removeEventListener("keydown", onKeyDown);
    };
  }, [mobileOpen]);

  const handleAdminLogin = async (e?: React.FormEvent, directEmail?: string, directPassword?: string) => {
    if (e) e.preventDefault();
    setAdminError(null);
    setAdminLoading(true);

    const emailToUse = (directEmail || adminEmail).trim();
    const passwordToUse = directPassword || adminPassword;

    try {
      const res = await apiFetch("/auth/login", {
        method: "POST",
        body: JSON.stringify({ email: emailToUse, password: passwordToUse }),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Authentication failed. Please verify admin credentials.");
      }
      if (data.role !== "super_admin" && data.role !== "inst_admin") {
        throw new Error(`Access Denied: Account role '${data.role}' is not granted Administrator privileges.`);
      }
      setAuth(data.access_token, data.role, data.full_name, data.institution_id, data.avatar_url);
    } catch (err: any) {
      setAdminError(err.message || "Failed to authenticate administrator.");
    } finally {
      setAdminLoading(false);
    }
  };

  if (!mounted) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-50 dark:bg-slate-950 text-slate-700 dark:text-slate-200">
        <div className="flex flex-col items-center gap-3">
          <div className="w-10 h-10 border-4 border-blue-600 border-t-transparent rounded-full animate-spin" />
          <span className="text-sm font-semibold tracking-wide">Initializing Control Center...</span>
        </div>
      </div>
    );
  }

  const isAuthorized = token && (role === "super_admin" || role === "inst_admin");

  // ═════════════════════════════════════════════════════════════════════════
  // IN-PAGE ADMIN ACCESS GATEWAY (Displays if unauthenticated or not super_admin)
  // ═════════════════════════════════════════════════════════════════════════
  if (!isAuthorized) {
    return (
      <div className="min-h-screen flex flex-col justify-between bg-slate-50 dark:bg-[#0A0F1D] text-slate-900 dark:text-slate-100 p-4 sm:p-6 transition-colors">
        {/* Top Bar - Clean, minimal navigation without logo */}
        <header className="w-full max-w-md mx-auto flex items-center justify-between py-2">
          <Link
            href="/"
            className="text-xs text-slate-500 hover:text-slate-800 dark:text-slate-400 dark:hover:text-white transition-colors flex items-center gap-1.5 font-medium"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            <span>Back to Home</span>
          </Link>
          <ThemeToggle />
        </header>

        {/* Center Gateway Card (Clean White Theme, Thin & Minimalist UI) */}
        <main className="w-full max-w-md mx-auto my-auto py-6">
          <div className="bg-white dark:bg-slate-900 border border-slate-200/90 dark:border-slate-800 rounded-2xl p-6 sm:p-8 shadow-sm dark:shadow-none space-y-6">
            {/* Header Branding */}
            <div className="text-center space-y-1.5">
              <div className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-semibold bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 border border-slate-200 dark:border-slate-700">
                <Lock className="w-3 h-3 text-slate-500 dark:text-slate-400" />
                <span>Restricted · Administrator Area</span>
              </div>
              <h1 className="text-xl sm:text-2xl font-bold text-slate-900 dark:text-white tracking-tight">
                Administration Sign In
              </h1>
              <p className="text-xs text-slate-500 dark:text-slate-400 leading-relaxed max-w-xs mx-auto">
                Enter your administrative credentials to manage system state, configure settings, and resolve requests.
              </p>
            </div>

            {/* Error Notice */}
            {adminError && (
              <div className="p-3 rounded-xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-900/60 text-rose-700 dark:text-rose-300 text-xs flex items-center gap-2.5">
                <AlertCircle className="w-4 h-4 shrink-0 text-rose-600 dark:text-rose-400" />
                <span>{adminError}</span>
              </div>
            )}

            {/* Clean Admin Sign-In Form */}
            <form onSubmit={(e) => handleAdminLogin(e)} className="space-y-4">
              <div className="space-y-1.5">
                <label className="text-[11px] font-semibold text-slate-600 dark:text-slate-300 uppercase tracking-wider">
                  Admin Email / Username
                </label>
                <div className="relative">
                  <Mail className="absolute left-3.5 top-3 w-4 h-4 text-slate-400" />
                  <input
                    type="text"
                    required
                    value={adminEmail}
                    onChange={(e) => setAdminEmail(e.target.value)}
                    placeholder="squid@11898 or admin@domain.com"
                    className="w-full bg-slate-50/70 focus:bg-white dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-xl pl-10 pr-3.5 py-2.5 text-xs text-slate-900 dark:text-white placeholder:text-slate-400 focus:outline-none focus:border-blue-600 focus:ring-1 focus:ring-blue-600 transition-colors"
                  />
                </div>
              </div>

              <div className="space-y-1.5">
                <label className="text-[11px] font-semibold text-slate-600 dark:text-slate-300 uppercase tracking-wider">
                  Password
                </label>
                <div className="relative">
                  <Lock className="absolute left-3.5 top-3 w-4 h-4 text-slate-400" />
                  <input
                    type={showPassword ? "text" : "password"}
                    required
                    value={adminPassword}
                    onChange={(e) => setAdminPassword(e.target.value)}
                    placeholder="••••••••••••"
                    className="w-full bg-slate-50/70 focus:bg-white dark:bg-slate-950 border border-slate-200 dark:border-slate-800 rounded-xl pl-10 pr-10 py-2.5 text-xs text-slate-900 dark:text-white placeholder:text-slate-400 focus:outline-none focus:border-blue-600 focus:ring-1 focus:ring-blue-600 transition-colors"
                  />
                  <button
                    type="button"
                    onClick={() => setShowPassword(!showPassword)}
                    className="absolute right-3.5 top-3 text-slate-400 hover:text-slate-600 dark:hover:text-slate-300 cursor-pointer"
                  >
                    {showPassword ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                  </button>
                </div>
              </div>

              <button
                type="submit"
                disabled={adminLoading}
                className="w-full py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 active:scale-[0.99] text-white font-semibold text-xs transition-all shadow-sm flex items-center justify-center gap-2 cursor-pointer disabled:opacity-60"
              >
                <KeyRound className="w-3.5 h-3.5" />
                <span>{adminLoading ? "Authenticating..." : "Log In to Administration"}</span>
              </button>
            </form>
          </div>
        </main>

        {/* Footer */}
        <footer className="w-full max-w-md mx-auto text-center text-xs text-slate-500 py-3 flex items-center justify-center gap-3">
          <div className="flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 dark:text-emerald-500" />
            <span>End-to-End Encrypted</span>
          </div>
          <span>•</span>
          <Link href="/login" className="text-slate-600 hover:text-blue-600 dark:text-slate-400 dark:hover:text-blue-400 transition-colors">
            Standard Login
          </Link>
        </footer>
      </div>
    );
  }

  // ═════════════════════════════════════════════════════════════════════════
  // FULL AUTHORIZED ADMIN CONSOLE
  // ═════════════════════════════════════════════════════════════════════════
  const currentNav = navItems.find((i) => i.href === pathname) || navItems[0];

  return (
    <div className="min-h-screen w-full overflow-x-hidden flex bg-slate-50 dark:bg-slate-950 text-slate-900 dark:text-slate-100 font-sans">
      {/* ─── DESKTOP SIDEBAR ────────────────────────────────────────── */}
      <aside className="hidden lg:flex flex-col w-60 bg-slate-900 text-slate-200 border-r border-slate-800 shrink-0 sticky top-0 h-screen">
        {/* Brand */}
        <div className="h-14 px-5 flex items-center gap-2.5 border-b border-slate-800 shrink-0">
          <div className="w-8 h-8 rounded-lg bg-blue-600 flex items-center justify-center text-white">
            <ShieldCheck className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <div className="font-bold text-white tracking-tight flex items-center gap-1.5 text-sm">
              Testora <span className="text-blue-300 font-mono text-[10px] uppercase px-1.5 py-0.5 rounded bg-blue-950/70 border border-blue-800">Admin</span>
            </div>
          </div>
        </div>

        {/* Navigation Links */}
        <nav className="flex-1 px-2.5 py-3 space-y-0.5 overflow-y-auto">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = pathname === item.href;
            const slug = item.href.replace("/admin/", "").replace("/admin", "overview");
            return (
              <Link
                key={item.href}
                href={item.href}
                data-tour={`admin-nav-${slug}`}
                className={`flex items-center gap-2.5 px-3 py-2 rounded-lg text-xs font-medium transition-colors ${
                  isActive
                    ? "bg-blue-600 text-white font-semibold"
                    : "text-slate-300 hover:text-white hover:bg-slate-800"
                }`}
              >
                <Icon className={`w-4 h-4 shrink-0 ${isActive ? "text-white" : "text-slate-400"}`} />
                <span className="flex-1 truncate">{item.name}</span>
              </Link>
            );
          })}
        </nav>

        {/* Bottom Profile & Return to Studio */}
        <div className="p-2.5 border-t border-slate-800 space-y-2 shrink-0">
          <Link
            href="/dashboard/teacher"
            className="flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs font-medium text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
          >
            <ArrowLeft className="w-3.5 h-3.5 shrink-0" />
            <span>Switch to Teacher Studio</span>
          </Link>

          <div className="px-2.5 py-2 rounded-lg bg-slate-800/60 border border-slate-800 flex items-center justify-between gap-2">
            <div className="min-w-0">
              <div className="text-xs font-semibold text-white truncate">{fullName || "Administrator"}</div>
              <div className="text-[10px] text-emerald-400 font-mono">
                {role === "super_admin" ? "SUPER_ADMIN" : "INST_ADMIN"}
              </div>
            </div>
            <button
              type="button"
              onClick={() => {
                logout();
                router.push("/login");
              }}
              title="Sign Out"
              aria-label="Sign Out"
              className="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-slate-800 transition-colors cursor-pointer shrink-0"
            >
              <LogOut className="w-4 h-4" />
            </button>
          </div>
        </div>
      </aside>

      {/* ─── MAIN CONTENT WRAPPER ───────────────────────────────────── */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Header Bar */}
        <header className="h-14 px-3 sm:px-5 lg:px-6 border-b border-slate-200 dark:border-slate-800 bg-white dark:bg-slate-900 flex items-center justify-between gap-2 shrink-0 sticky top-0 z-20">
          <div className="flex items-center gap-2.5 min-w-0">
            <button
              type="button"
              onClick={() => setMobileOpen(true)}
              aria-label="Open admin menu"
              className="lg:hidden p-2 rounded-lg text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer shrink-0"
            >
              <Menu className="w-5 h-5" />
            </button>

            {/* Breadcrumb */}
            <div className="flex items-center gap-1.5 text-xs font-medium text-slate-500 dark:text-slate-400 min-w-0">
              <span className="text-slate-400 shrink-0">Admin</span>
              <ChevronRight className="w-3.5 h-3.5 text-slate-400 shrink-0" />
              <span className="font-semibold text-slate-900 dark:text-slate-100 truncate">{currentNav.name}</span>
            </div>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            <TourLauncherButton variant="header" />
            <ThemeToggle />
          </div>
        </header>

        {/* Mobile Navigation Drawer */}
        {mobileOpen && (
          <div className="lg:hidden fixed inset-0 z-50 bg-slate-950/75 flex" role="dialog" aria-modal="true" aria-label="Admin Navigation">
            <div className="w-72 max-w-[85vw] bg-slate-900 text-white h-full flex flex-col border-r border-slate-800">
              <div className="h-14 px-4 flex items-center justify-between border-b border-slate-800 shrink-0">
                <div className="flex items-center gap-2">
                  <ShieldCheck className="w-4 h-4 text-blue-400" />
                  <span className="font-bold text-sm">Testora Admin</span>
                </div>
                <button
                  type="button"
                  onClick={() => setMobileOpen(false)}
                  aria-label="Close navigation menu"
                  className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 cursor-pointer"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>
              <nav className="flex-1 p-3 space-y-0.5 overflow-y-auto overscroll-contain">
                {navItems.map((item) => {
                  const Icon = item.icon;
                  const isActive = pathname === item.href;
                  return (
                    <Link
                      key={item.href}
                      href={item.href}
                      onClick={() => setMobileOpen(false)}
                      className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-xs font-medium ${
                        isActive ? "bg-blue-600 text-white font-semibold" : "text-slate-300 hover:bg-slate-800"
                      }`}
                    >
                      <Icon className="w-4 h-4 shrink-0" />
                      <span className="truncate">{item.name}</span>
                    </Link>
                  );
                })}
              </nav>
              <div className="p-3 border-t border-slate-800 space-y-2 shrink-0">
                <Link
                  href="/dashboard/teacher"
                  onClick={() => setMobileOpen(false)}
                  className="flex items-center gap-2 px-3 py-2 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800"
                >
                  <ArrowLeft className="w-3.5 h-3.5 shrink-0" />
                  <span>Switch to Teacher Studio</span>
                </Link>
                <div className="px-3 py-2 rounded-lg bg-slate-800/70 border border-slate-800 flex items-center justify-between gap-2">
                  <div className="min-w-0">
                    <div className="text-xs font-semibold text-white truncate">{fullName || "Administrator"}</div>
                    <div className="text-[10px] text-emerald-400 font-mono">
                      {role === "super_admin" ? "SUPER_ADMIN" : "INST_ADMIN"}
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={() => {
                      setMobileOpen(false);
                      logout();
                      router.push("/login");
                    }}
                    title="Sign Out"
                    aria-label="Sign Out"
                    className="p-1.5 rounded-lg text-slate-300 hover:text-rose-400 hover:bg-slate-800 cursor-pointer shrink-0"
                  >
                    <LogOut className="w-4 h-4" />
                  </button>
                </div>
              </div>
            </div>
            <div className="flex-1" onClick={() => setMobileOpen(false)} />
          </div>
        )}

        {/* Main Content Area */}
        <main className="flex-1 p-3 sm:p-5 lg:p-6 min-w-0">
          <div className="max-w-7xl mx-auto w-full min-w-0">{children}</div>
        </main>
      </div>
      <OnboardingHost />
    </div>
  );
}
