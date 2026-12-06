"use client";

import { useEffect, useState, useMemo, Suspense } from "react";
import { apiFetch, API_V1 } from "../../../lib/api";
import { parseUtcDate, formatLocalizedTime, formatLocalizedDate } from "../../../lib/dateUtils";
import { useAuthStore } from "../../../store/authStore";
import { 
  Award, Calendar, FileText, CheckCircle, TrendingUp, BookOpen, Download,
  Trophy, Target, BarChart3, XCircle, ChevronDown, ChevronUp, Medal,
  RefreshCw, CheckCircle2, AlertCircle, Clock, Sparkles, User, Users, ArrowRight, ArrowLeft,
  BookMarked, HelpCircle, ShieldCheck, GraduationCap, Play, Key, Lock, Check,
  Timer, ChevronRight, ExternalLink, FileCode2, Building2, Copy, Search, Filter, Layers,
  ClipboardList, SlidersHorizontal, MessageSquare
} from "lucide-react";
import MathText from "../../../components/MathText";
import FeaturedHighYieldTests from "../../../components/FeaturedHighYieldTests";
import CompanyPlacementTests from "./_components/CompanyPlacementTests";
import MockTestLibrary from "./_components/MockTestLibrary";
import QuestionBankPractice from "./_components/QuestionBankPractice";
import { ClassroomWorkspace } from "../classrooms/_components/ClassroomWorkspace";
import { StudyMaterialContent } from "../study-material/_components/StudyMaterialContent";
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip, RadarChart, PolarGrid, PolarAngleAxis, Radar } from "recharts";
import { useRouter } from "next/navigation";

export default function StudentDashboard() {
  const router = useRouter();
  const { token, fullName, role } = useAuthStore();
  const [mounted, setMounted] = useState(false);
  const effectiveToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null) || "";
  
  // Data States
  const [assignedExams, setAssignedExams] = useState<any[]>([]);
  const [directCodeInput, setDirectCodeInput] = useState("");
  const [submissions, setSubmissions] = useState<any[]>([]);
  const [selectedSubId, setSelectedSubId] = useState<string | null>(null);
  const [selectedSubDetail, setSelectedSubDetail] = useState<any | null>(null);
  const [leaderboard, setLeaderboard] = useState<any[]>([]);
  
  // UI States
  const [activePortalTab, setActivePortalTab] = useState<"assigned" | "company-tests" | "mock-tests" | "question-bank" | "classrooms" | "submissions" | "progress" | "certificates" | "study-materials">("assigned");
  const [loadingDetail, setLoadingDetail] = useState(false);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const [activeViewTab, setActiveViewTab] = useState<"questions" | "topics" | "leaderboard">("questions");
  const [studentsList, setStudentsList] = useState<any[]>([]);
  const [selectedStudentFilter, setSelectedStudentFilter] = useState<string>("");
  const [progressData, setProgressData] = useState<any | null>(null);
  const [mobileViewingDetail, setMobileViewingDetail] = useState(false);

  // Search & Status Filter for Assigned Exams
  const [searchQuery, setSearchQuery] = useState("");
  const [statusFilter, setStatusFilter] = useState<"all" | "ongoing" | "upcoming" | "ended">("all");
  const [showFilterDropdown, setShowFilterDropdown] = useState(false);
  const [copiedUserExamId, setCopiedUserExamId] = useState<string | null>(null);
  const [copiedPassExamId, setCopiedPassExamId] = useState<string | null>(null);

  const copySingleCred = (type: "user" | "pass", examId: string, value: string) => {
    if (!value) return;
    navigator.clipboard.writeText(value);
    if (type === "user") {
      setCopiedUserExamId(examId);
      setTimeout(() => setCopiedUserExamId(null), 2000);
    } else {
      setCopiedPassExamId(examId);
      setTimeout(() => setCopiedPassExamId(null), 2000);
    }
  };

  // Certificates State
  const [certificates, setCertificates] = useState<any[]>([]);
  const [loadingCertificates, setLoadingCertificates] = useState(false);
  const [copiedCertId, setCopiedCertId] = useState<string | null>(null);

  const fetchCertificates = async () => {
    setLoadingCertificates(true);
    try {
      const res = await apiFetch("/certificates/my-certificates", { token });
      if (res.ok) {
        setCertificates(await res.json());
      }
    } catch {
      // ignore
    } finally {
      setLoadingCertificates(false);
    }
  };

  const fetchProgressData = async () => {
    try {
      const res = await apiFetch("/reports/my-progress", { token });
      if (res.ok) {
        setProgressData(await res.json());
      }
    } catch {}
  };

  const isTeacher = role === "teacher" || role === "inst_admin" || role === "super_admin";

  const fetchData = async (isManual = false) => {
    if (isManual) setIsRefreshing(true);
    try {
      // 1. If teacher previewing, fetch student directory
      if (isTeacher) {
        try {
          const sRes = await apiFetch("/students/", { token });
          const sData = await sRes.json();
          if (sRes.ok && Array.isArray(sData)) {
            setStudentsList(sData);
          }
        } catch {}
      }

      // 2. Fetch Assigned / Active Exams
      try {
        const aRes = await apiFetch("/students/assigned-exams", { token });
        const aData = await aRes.json();
        if (aRes.ok && Array.isArray(aData)) {
          setAssignedExams(aData);
        }
      } catch {}

      // 3. Fetch Submissions
      const url = selectedStudentFilter ? `/reports/my-submissions?student_id=${selectedStudentFilter}` : "/reports/my-submissions";
      const res = await apiFetch(url, { token });
      const data = await res.json();
      if (res.ok && Array.isArray(data)) {
        setSubmissions(data);
        if (data.length > 0) {
          const firstId = selectedSubId || data[0].id;
          setSelectedSubId(firstId);
          loadSubDetail(firstId);
        } else {
          setSelectedSubId(null);
          setSelectedSubDetail(null);
        }
      }

      // 4. Fetch Student Progress Analytics
      fetchProgressData();

      // 5. Fetch Issued Certificates
      fetchCertificates();
    } catch {
    } finally {
      if (isManual) setIsRefreshing(false);
    }
  };

  useEffect(() => {
    setMounted(true);
    const storedToken = typeof window !== "undefined" ? localStorage.getItem("token") : null;
    if (token || storedToken) {
      fetchData();
    }

    if (typeof window !== "undefined") {
      const handleUrlSync = () => {
        const p = new URLSearchParams(window.location.search);
        const tabParam = p.get("tab");
        if (tabParam === "certificates") {
          setActivePortalTab("certificates");
        } else if (tabParam === "company-tests") {
          setActivePortalTab("company-tests");
        } else if (tabParam === "mock-tests") {
          setActivePortalTab("mock-tests");
        } else if (tabParam === "question-bank") {
          setActivePortalTab("question-bank");
        } else if (tabParam === "classrooms" || tabParam === "groups" || tabParam === "chats") {
          setActivePortalTab("classrooms");
        } else if (tabParam === "study-materials" || tabParam === "study-material") {
          setActivePortalTab("study-materials");
        } else if (tabParam === "submissions") {
          setActivePortalTab("submissions");
        } else if (tabParam === "progress") {
          setActivePortalTab("progress");
        } else {
          setActivePortalTab("assigned");
        }
      };

      handleUrlSync();

      const handleSwitchTab = (e: any) => {
        if (!e.detail || e.detail === "assigned" || e.detail === "overview" || e.detail === "all") {
          setActivePortalTab("assigned");
          setMobileViewingDetail(false);
          setSelectedSubId(null);
          setSelectedSubDetail(null);
        } else if (e.detail === "company-tests") {
          setActivePortalTab("company-tests");
        } else if (e.detail === "mock-tests") {
          setActivePortalTab("mock-tests");
        } else if (e.detail === "question-bank") {
          setActivePortalTab("question-bank");
        } else if (e.detail === "classrooms" || e.detail === "groups" || e.detail === "chats") {
          setActivePortalTab("classrooms");
        } else if (e.detail === "certificates") {
          setActivePortalTab("certificates");
        } else if (e.detail === "study-materials" || e.detail === "study-material") {
          setActivePortalTab("study-materials");
        } else if (e.detail === "submissions") {
          setActivePortalTab("submissions");
        } else if (e.detail === "progress") {
          setActivePortalTab("progress");
        }
      };

      window.addEventListener("popstate", handleUrlSync);
      window.addEventListener("hashchange", handleUrlSync);
      window.addEventListener("switch-tab", handleSwitchTab);
      return () => {
        window.removeEventListener("popstate", handleUrlSync);
        window.removeEventListener("hashchange", handleUrlSync);
        window.removeEventListener("switch-tab", handleSwitchTab);
      };
    }
  }, [token, selectedStudentFilter]);

  const loadSubDetail = async (subId: string) => {
    setSelectedSubId(subId);
    setMobileViewingDetail(true);
    setLoadingDetail(true);
    try {
      const res = await apiFetch(`/reports/submission-detail/${subId}`, { token });
      const data = await res.json();
      if (res.ok) {
        setSelectedSubDetail(data);
        if (data.exam_id) {
          const lbRes = await apiFetch(`/reports/leaderboard/${data.exam_id}`, { token });
          const lbData = await lbRes.json();
          if (lbRes.ok && Array.isArray(lbData)) {
            setLeaderboard(lbData);
          }
        }
      }
    } catch {
    } finally {
      setLoadingDetail(false);
    }
  };

  // ── Overall KPIs ──
  const stats = useMemo(() => {
    if (submissions.length === 0) return { best: 0, avg: 0, count: 0, passRate: 0 };
    const percs = submissions.map(s => Number(s.percentage) || 0);
    const best = Math.max(...percs);
    const avg = percs.reduce((a, b) => a + b, 0) / percs.length;
    const passed = submissions.filter(s => (s.percentage || 0) >= 50).length;
    return {
      best: Math.round(best),
      avg: Math.round(avg),
      count: submissions.length,
      passRate: Math.round((passed / submissions.length) * 100)
    };
  }, [submissions]);

  const liveExamsCount = useMemo(() => {
    return assignedExams.filter(e => e.status === "active" && !e.has_submitted).length;
  }, [assignedExams]);

  const examStats = useMemo(() => {
    let total = assignedExams.length;
    let ongoing = 0;
    let upcoming = 0;
    let ended = 0;

    assignedExams.forEach((exam) => {
      const isSub = exam.has_submitted || exam.attempt_status === "submitted" || exam.attempt_status === "auto_submitted";
      if (!isSub && (exam.status === "active" || exam.status === "ongoing" || exam.status === "live")) {
        ongoing++;
      } else if (!isSub && (exam.status === "scheduled" || exam.status === "upcoming")) {
        upcoming++;
      } else {
        ended++;
      }
    });

    return { total, ongoing, upcoming, ended };
  }, [assignedExams]);

  const filteredExams = useMemo(() => {
    return assignedExams.filter((exam) => {
      const q = searchQuery.toLowerCase().trim();
      const matchesSearch =
        !q ||
        exam.name?.toLowerCase().includes(q) ||
        exam.exam_code?.toLowerCase().includes(q) ||
        exam.teacher_name?.toLowerCase().includes(q) ||
        exam.subject_name?.toLowerCase().includes(q);

      if (!matchesSearch) return false;

      const isSub = exam.has_submitted || exam.attempt_status === "submitted" || exam.attempt_status === "auto_submitted";

      if (statusFilter === "ongoing") {
        return !isSub && (exam.status === "active" || exam.status === "ongoing" || exam.status === "live");
      }
      if (statusFilter === "upcoming") {
        return !isSub && (exam.status === "scheduled" || exam.status === "upcoming");
      }
      if (statusFilter === "ended") {
        return isSub || exam.status === "ended" || exam.status === "closed" || exam.status === "completed";
      }
      return true;
    });
  }, [assignedExams, searchQuery, statusFilter]);

  return (
    <div className="space-y-4 sm:space-y-5 max-w-7xl mx-auto pb-20 sm:pb-12 w-full">
      
      {/* ═══════ TOP NAVIGATION SWITCHER BAR ═══════ */}
      <div className="hidden sm:block bg-white dark:bg-[#111C31] border border-slate-200/90 dark:border-slate-800 rounded-2xl p-2.5 sm:p-3 shadow-xs space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          {/* Portal View Switcher Tabs */}
          <div className="flex items-center gap-1.5 overflow-x-auto pb-0.5 scrollbar-none touch-pan-x flex-1">
            <button
              onClick={() => setActivePortalTab("assigned")}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                activePortalTab === "assigned"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <Play className="h-3.5 w-3.5" />
              <span className="sm:hidden">Assigned ({assignedExams.length})</span>
              <span className="hidden sm:inline">Assigned & Live Tests ({assignedExams.length})</span>
            </button>

            <button
              data-tour="student-tab-mock-tests"
              onClick={() => setActivePortalTab("mock-tests")}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                (activePortalTab as string) === "mock-tests"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <GraduationCap className="h-3.5 w-3.5" />
              <span className="sm:hidden">Mock Tests</span>
              <span className="hidden sm:inline">Mock Test Library</span>
              <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-emerald-500 text-white ml-0.5">
                Free
              </span>
            </button>

            <button
              data-tour="student-tab-company-tests"
              onClick={() => setActivePortalTab("company-tests")}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                (activePortalTab as string) === "company-tests"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <Building2 className="h-3.5 w-3.5" />
              <span className="sm:hidden">Placement Tests</span>
              <span className="hidden sm:inline">Placement Tests</span>
              <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-blue-500 text-white ml-0.5">
                Arena
              </span>
            </button>

            <button
              data-tour="student-tab-submissions"
              onClick={() => setActivePortalTab("submissions")}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                activePortalTab === "submissions"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <Trophy className="h-3.5 w-3.5" />
              <span className="sm:hidden">Submissions ({submissions.length})</span>
              <span className="hidden sm:inline">Submissions ({submissions.length})</span>
            </button>

            <button
              data-tour="student-tab-progress"
              onClick={() => setActivePortalTab("progress")}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                activePortalTab === "progress"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <TrendingUp className="h-3.5 w-3.5" />
              <span>Mastery</span>
            </button>

            <button
              data-tour="student-tab-certificates"
              onClick={() => {
                setActivePortalTab("certificates");
                fetchCertificates();
              }}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                (activePortalTab as string) === "certificates"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <Award className="h-3.5 w-3.5" />
              <span>Certificates</span>
              {certificates.length > 0 && (
                <span className="px-1.5 py-0.2 rounded-full text-[10px] font-extrabold bg-emerald-500 text-white ml-0.5">
                  {certificates.length}
                </span>
              )}
            </button>

            <button
              data-tour="student-tab-study-materials"
              onClick={() => {
                setActivePortalTab("study-materials");
                window.history.pushState(null, "", "/dashboard/student?tab=study-materials");
              }}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                (activePortalTab as string) === "study-materials"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <BookOpen className="h-3.5 w-3.5" />
              <span>Study Notes</span>
            </button>
            <button
              data-tour="student-tab-classrooms"
              onClick={() => {
                setActivePortalTab("classrooms");
                window.history.pushState(null, "", "/dashboard/student?tab=classrooms");
              }}
              className={`px-3 py-1.5 sm:px-3.5 sm:py-2 rounded-xl text-xs font-bold transition-all flex items-center gap-1.5 shrink-0 cursor-pointer ${
                (activePortalTab as string) === "classrooms"
                  ? "bg-blue-600 text-white shadow-xs"
                  : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white"
              }`}
            >
              <MessageSquare className="h-3.5 w-3.5" />
              <span>Group Chat &amp; Classrooms</span>
            </button>
          </div>

          {/* Right Action Icons: Filter on desktop + Refresh button */}
          <div className="flex items-center gap-1.5 shrink-0">
            {isTeacher && studentsList.length > 0 && (
              <div className="hidden sm:flex items-center gap-1.5 bg-slate-100 dark:bg-slate-800 px-2.5 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 text-xs">
                <Users className="h-3.5 w-3.5 text-blue-600 dark:text-blue-400 shrink-0" />
                <select
                  value={selectedStudentFilter}
                  onChange={(e) => setSelectedStudentFilter(e.target.value)}
                  className="bg-transparent text-xs font-semibold text-slate-800 dark:text-slate-200 focus:outline-none cursor-pointer max-w-[130px] truncate"
                >
                  <option value="">All Students</option>
                  {studentsList.map((st) => (
                    <option key={st.id} value={st.id}>
                      {st.full_name}
                    </option>
                  ))}
                </select>
              </div>
            )}

            <button
              onClick={() => fetchData(true)}
              disabled={isRefreshing}
              title="Refresh Portal Data"
              className="w-8 h-8 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800/80 hover:bg-slate-100 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 flex items-center justify-center transition-all cursor-pointer shadow-2xs active:scale-95 disabled:opacity-50"
            >
              <RefreshCw className={`h-4 w-4 ${isRefreshing ? "animate-spin text-blue-600" : ""}`} />
            </button>
          </div>
        </div>

        {/* Mobile Dedicated Student Filter Bar for Teachers */}
        {isTeacher && studentsList.length > 0 && (
          <div className="flex sm:hidden items-center justify-between gap-2 bg-slate-100 dark:bg-slate-800 px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 text-xs">
            <span className="text-[11px] font-medium text-slate-500 dark:text-slate-400 flex items-center gap-1.5 shrink-0">
              <Users className="h-3.5 w-3.5 text-blue-600 dark:text-blue-400" />
              <span>Inspect Student:</span>
            </span>
            <select
              value={selectedStudentFilter}
              onChange={(e) => setSelectedStudentFilter(e.target.value)}
              className="bg-transparent text-xs font-semibold text-slate-800 dark:text-slate-200 focus:outline-none cursor-pointer flex-1 text-right max-w-[200px] truncate"
            >
              <option value="">All Students ({studentsList.length})</option>
              {studentsList.map((st) => (
                <option key={st.id} value={st.id}>
                  {st.full_name}
                </option>
              ))}
            </select>
          </div>
        )}
      </div>

      {/* ═══════ OVERALL KPI STATS (SHOWN ON SUBMISSIONS / PROGRESS TABS) ═══════ */}
      {(activePortalTab === "submissions" || activePortalTab === "progress") && (
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 md:gap-4">
          <div className="bg-white dark:bg-[#111C31] rounded-2xl p-4 border border-slate-200 dark:border-slate-800 shadow-xs">
            <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400 uppercase tracking-wider">Quizzes Completed</div>
            <div className="text-2xl font-bold text-slate-900 dark:text-white mt-1">{stats.count}</div>
            <div className="text-[10px] text-slate-400 mt-0.5">Attempted assessments</div>
          </div>

          <div className="bg-white dark:bg-[#111C31] rounded-2xl p-4 border border-slate-200 dark:border-slate-800 shadow-xs">
            <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400 uppercase tracking-wider">Overall Average</div>
            <div className="text-2xl font-bold text-blue-600 dark:text-blue-400 mt-1">{stats.avg}%</div>
            <div className="text-[10px] text-slate-400 mt-0.5">Cohort grade average</div>
          </div>

          <div className="bg-white dark:bg-[#111C31] rounded-2xl p-4 border border-slate-200 dark:border-slate-800 shadow-xs">
            <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400 uppercase tracking-wider">Best Quiz Score</div>
            <div className="text-2xl font-bold text-emerald-600 dark:text-emerald-400 mt-1">{stats.best}%</div>
            <div className="text-[10px] text-slate-400 mt-0.5">Highest recorded score</div>
          </div>

          <div className="bg-white dark:bg-[#111C31] rounded-2xl p-4 border border-slate-200 dark:border-slate-800 shadow-xs">
            <div className="text-[11px] font-medium text-slate-500 dark:text-slate-400 uppercase tracking-wider">Pass Rate</div>
            <div className="text-2xl font-bold text-indigo-600 dark:text-indigo-400 mt-1">{stats.passRate}%</div>
            <div className="text-[10px] text-slate-400 mt-0.5">Quizzes cleared successfully</div>
          </div>
        </div>
      )}

      {/* ═══════ COMPACT RETURN BAR FOR FEATURE PAGES ═══════ */}
      {activePortalTab !== "assigned" && (
        <div className="flex items-center justify-between gap-3 pt-1">
          <button
            type="button"
            onClick={() => {
              setActivePortalTab("assigned");
              setMobileViewingDetail(false);
              setSelectedSubId(null);
              setSelectedSubDetail(null);
              window.history.pushState(null, "", "/dashboard/student");
              window.dispatchEvent(new CustomEvent("switch-tab", { detail: "assigned" }));
              window.scrollTo(0, 0);
            }}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white dark:bg-[#111C31] border border-slate-200/90 dark:border-slate-800 text-xs font-bold text-slate-700 dark:text-slate-200 hover:text-blue-600 dark:hover:text-blue-400 hover:border-blue-300 dark:hover:border-blue-700 shadow-2xs transition-all cursor-pointer group active:scale-95 shrink-0"
            title="Back to Student Dashboard"
          >
            <ArrowLeft className="w-4 h-4 transition-transform group-hover:-translate-x-0.5 text-slate-500 dark:text-slate-400 group-hover:text-blue-600 dark:group-hover:text-blue-400" />
            <span>Back</span>
          </button>
          <span className="text-[11px] sm:text-xs font-semibold text-slate-500 dark:text-slate-400 truncate text-right">
            {activePortalTab === "mock-tests" && "Mock Test Library"}
            {activePortalTab === "company-tests" && "Placement Arena"}
            {activePortalTab === "question-bank" && "Question Bank (50 Sets)"}
            {activePortalTab === "classrooms" && "Group Chat & Classrooms"}
            {activePortalTab === "certificates" && "Certificates"}
            {activePortalTab === "study-materials" && "Placement Study Materials & Notes"}
            {activePortalTab === "submissions" && "Completed Tests & Score Reports"}
            {activePortalTab === "progress" && "Learning Trends & Analytics"}
          </span>
        </div>
      )}

      {/* ═══════ SECTION 1: ASSIGNED & LIVE EXAMS VIEW ═══════ */}
      {activePortalTab === "assigned" && (
        <div className="space-y-4">
          
          {/* ═══════ INDIGO HERO BANNER WITH 4 CLICKABLE METRIC CARDS ═══════ */}
          <div data-tour="student-hero-banner" className="relative overflow-hidden rounded-2xl sm:rounded-3xl bg-gradient-to-r from-[#172554] via-[#1E3A8A] to-[#1E1B4B] p-4 sm:p-6 text-white shadow-xl border border-indigo-700/40">
            {/* Background glowing ambient light */}
            <div className="absolute -top-12 -right-12 w-48 h-48 rounded-full bg-blue-500/20 blur-3xl pointer-events-none" />
            <div className="absolute -bottom-12 -left-12 w-48 h-48 rounded-full bg-indigo-500/20 blur-3xl pointer-events-none" />

            {/* Top Row: Title, Subtitle & 3D Tilted Exam Sheet Illustration */}
            <div className="flex items-start justify-between gap-3 relative z-10">
              <div className="space-y-1 max-w-lg">
                <h1 className="text-lg sm:text-2xl font-black tracking-tight text-white leading-tight">
                  Available &amp; Scheduled Examinations
                </h1>
                <p className="text-xs sm:text-sm text-indigo-200/90 font-medium">
                  Manage your upcoming and completed assessments
                </p>
              </div>

              {/* Tilted Floating Exam Document Illustration */}
              <div className="shrink-0 hidden xs:flex items-center justify-center">
                <div className="relative w-16 h-20 sm:w-20 sm:h-24 rounded-xl bg-white/95 dark:bg-slate-900/95 shadow-2xl border border-white/40 p-2 transform rotate-6 hover:rotate-0 transition-transform duration-300">
                  <div className="space-y-1.5">
                    <div className="flex items-center gap-1">
                      <div className="w-2.5 h-2.5 rounded-full bg-indigo-600 flex items-center justify-center">
                        <Check className="w-1.5 h-1.5 text-white stroke-[3]" />
                      </div>
                      <div className="h-1.5 w-7 bg-indigo-200 dark:bg-indigo-900 rounded-full" />
                    </div>
                    <div className="flex items-center gap-1">
                      <div className="w-2.5 h-2.5 rounded-full bg-indigo-600 flex items-center justify-center">
                        <Check className="w-1.5 h-1.5 text-white stroke-[3]" />
                      </div>
                      <div className="h-1.5 w-9 bg-slate-200 dark:bg-slate-700 rounded-full" />
                    </div>
                    <div className="flex items-center gap-1">
                      <div className="w-2.5 h-2.5 rounded-full bg-indigo-600 flex items-center justify-center">
                        <Check className="w-1.5 h-1.5 text-white stroke-[3]" />
                      </div>
                      <div className="h-1.5 w-6 bg-slate-200 dark:bg-slate-700 rounded-full" />
                    </div>
                    <div className="flex items-center gap-1 pt-0.5">
                      <div className="w-2.5 h-2.5 rounded-full bg-indigo-300 flex items-center justify-center">
                        <div className="w-1 h-1 rounded-full bg-indigo-700" />
                      </div>
                      <div className="h-1.5 w-8 bg-slate-200 dark:bg-slate-700 rounded-full" />
                    </div>
                  </div>
                  <div className="absolute -bottom-1 -right-1 w-6 h-6 rounded-full bg-gradient-to-tr from-amber-400 to-orange-500 shadow-md flex items-center justify-center text-[10px] font-black text-white">
                    ★
                  </div>
                </div>
              </div>
            </div>

            {/* 4 Clickable Filter Cards Row inside Hero Banner */}
            <div className="grid grid-cols-4 gap-2 sm:gap-3 mt-4 relative z-10">
              {/* Card 1: Total */}
              <button
                type="button"
                onClick={() => setStatusFilter("all")}
                className={`p-2 sm:p-3 rounded-xl sm:rounded-2xl transition-all cursor-pointer flex flex-col items-center justify-center text-center shadow-xs ${
                  statusFilter === "all"
                    ? "bg-white text-slate-900 ring-2 ring-blue-400 shadow-md scale-[1.02]"
                    : "bg-white/90 hover:bg-white text-slate-800 border border-white/30 backdrop-blur-md"
                }`}
              >
                <div className="flex items-center gap-1.5">
                  <Calendar className="w-3.5 h-3.5 sm:w-4 sm:h-4 text-indigo-600" />
                  <span className="text-sm sm:text-lg font-black leading-none">{examStats.total}</span>
                </div>
                <span className="text-[10px] sm:text-xs font-bold text-slate-600 mt-1">Total</span>
              </button>

              {/* Card 2: Upcoming */}
              <button
                type="button"
                onClick={() => setStatusFilter("upcoming")}
                className={`p-2 sm:p-3 rounded-xl sm:rounded-2xl transition-all cursor-pointer flex flex-col items-center justify-center text-center shadow-xs ${
                  statusFilter === "upcoming"
                    ? "bg-white text-slate-900 ring-2 ring-emerald-400 shadow-md scale-[1.02]"
                    : "bg-white/90 hover:bg-white text-slate-800 border border-white/30 backdrop-blur-md"
                }`}
              >
                <div className="flex items-center gap-1.5">
                  <CheckCircle2 className="w-3.5 h-3.5 sm:w-4 sm:h-4 text-emerald-600" />
                  <span className="text-sm sm:text-lg font-black leading-none">{examStats.upcoming}</span>
                </div>
                <span className="text-[10px] sm:text-xs font-bold text-slate-600 mt-1">Upcoming</span>
              </button>

              {/* Card 3: Ongoing */}
              <button
                type="button"
                onClick={() => setStatusFilter("ongoing")}
                className={`p-2 sm:p-3 rounded-xl sm:rounded-2xl transition-all cursor-pointer flex flex-col items-center justify-center text-center shadow-xs ${
                  statusFilter === "ongoing"
                    ? "bg-white text-slate-900 ring-2 ring-blue-500 shadow-md scale-[1.02]"
                    : "bg-white/90 hover:bg-white text-slate-800 border border-white/30 backdrop-blur-md"
                }`}
              >
                <div className="flex items-center gap-1.5">
                  <Play className="w-3.5 h-3.5 sm:w-4 sm:h-4 text-blue-600 fill-blue-600" />
                  <span className="text-sm sm:text-lg font-black leading-none">{examStats.ongoing}</span>
                </div>
                <span className="text-[10px] sm:text-xs font-bold text-slate-600 mt-1">Ongoing</span>
              </button>

              {/* Card 4: Ended */}
              <button
                type="button"
                onClick={() => setStatusFilter("ended")}
                className={`p-2 sm:p-3 rounded-xl sm:rounded-2xl transition-all cursor-pointer flex flex-col items-center justify-center text-center shadow-xs ${
                  statusFilter === "ended"
                    ? "bg-white text-slate-900 ring-2 ring-purple-400 shadow-md scale-[1.02]"
                    : "bg-white/90 hover:bg-white text-slate-800 border border-white/30 backdrop-blur-md"
                }`}
              >
                <div className="flex items-center gap-1.5">
                  <Clock className="w-3.5 h-3.5 sm:w-4 sm:h-4 text-purple-600" />
                  <span className="text-sm sm:text-lg font-black leading-none">{examStats.ended}</span>
                </div>
                <span className="text-[10px] sm:text-xs font-bold text-slate-600 mt-1">Ended</span>
              </button>
            </div>
          </div>

          {/* ═══════ SEARCH & FILTER BAR ═══════ */}
          <div data-tour="student-exam-filters" className="flex items-center gap-2">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Search by code, title or instructor..."
                className="w-full pl-9 pr-8 py-2.5 rounded-xl border border-slate-200 dark:border-slate-800 bg-white dark:bg-[#111C31] text-xs font-medium text-slate-900 dark:text-white placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500/20 focus:border-blue-500 shadow-2xs transition-all"
              />
              {searchQuery && (
                <button 
                  type="button" 
                  onClick={() => setSearchQuery("")}
                  className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 p-0.5"
                >
                  <XCircle className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* Filter Trigger Button */}
            <div className="relative">
              <button
                type="button"
                onClick={() => setShowFilterDropdown(!showFilterDropdown)}
                className={`p-2.5 rounded-xl border transition-all cursor-pointer shadow-2xs flex items-center justify-center ${
                  statusFilter !== "all"
                    ? "bg-blue-50 dark:bg-blue-950/60 border-blue-300 dark:border-blue-700 text-blue-600 dark:text-blue-400"
                    : "bg-white dark:bg-[#111C31] border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800"
                }`}
                title="Filter Assessments"
              >
                <SlidersHorizontal className="w-4 h-4" />
              </button>

              {showFilterDropdown && (
                <div className="absolute right-0 top-full mt-2 w-48 bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 rounded-xl shadow-xl p-1.5 z-30 animate-in fade-in zoom-in-95 duration-150">
                  <div className="px-2 py-1 text-[10px] font-bold uppercase tracking-wider text-slate-400">
                    Filter by Status
                  </div>
                  {(["all", "ongoing", "upcoming", "ended"] as const).map((filter) => (
                    <button
                      key={filter}
                      type="button"
                      onClick={() => {
                        setStatusFilter(filter);
                        setShowFilterDropdown(false);
                      }}
                      className={`w-full text-left px-2.5 py-1.5 rounded-lg text-xs font-semibold flex items-center justify-between transition-colors cursor-pointer ${
                        statusFilter === filter
                          ? "bg-blue-50 dark:bg-blue-950/50 text-blue-600 dark:text-blue-400 font-bold"
                          : "text-slate-700 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800"
                      }`}
                    >
                      <span className="capitalize">{filter === "all" ? "All Assessments" : filter}</span>
                      {statusFilter === filter && <Check className="w-3.5 h-3.5" />}
                    </button>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Active Filter Pill if Filtered */}
          {(statusFilter !== "all" || searchQuery) && (
            <div className="flex items-center gap-2 text-xs">
              <span className="text-slate-400 font-medium">Filtering by:</span>
              {statusFilter !== "all" && (
                <span className="px-2 py-0.5 rounded-lg bg-indigo-50 dark:bg-indigo-950/50 border border-indigo-200 dark:border-indigo-800 text-indigo-700 dark:text-indigo-300 text-[11px] font-semibold flex items-center gap-1">
                  <span className="capitalize">{statusFilter}</span>
                  <button type="button" onClick={() => setStatusFilter("all")} className="hover:text-indigo-900">
                    <XCircle className="w-3 h-3" />
                  </button>
                </span>
              )}
              {searchQuery && (
                <span className="px-2 py-0.5 rounded-lg bg-blue-50 dark:bg-blue-950/50 border border-blue-200 dark:border-blue-800 text-blue-700 dark:text-blue-300 text-[11px] font-semibold flex items-center gap-1">
                  <span>"{searchQuery}"</span>
                  <button type="button" onClick={() => setSearchQuery("")} className="hover:text-blue-900">
                    <XCircle className="w-3 h-3" />
                  </button>
                </span>
              )}
              <button
                type="button"
                onClick={() => {
                  setStatusFilter("all");
                  setSearchQuery("");
                }}
                className="text-[11px] font-bold text-red-500 hover:underline ml-1 cursor-pointer"
              >
                Clear Filters
              </button>
            </div>
          )}

          {/* ═══════ ASSESSMENT CARDS (MATCHES USER SCREENSHOT) ═══════ */}
          <div data-tour="student-exams-grid">
          {filteredExams.length === 0 ? (
            <div className="bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 rounded-2xl p-12 text-center space-y-3 shadow-xs">
              <BookOpen className="h-10 w-10 text-slate-400 mx-auto opacity-50" />
              <h3 className="font-bold text-base text-slate-900 dark:text-white">
                {assignedExams.length === 0 ? "No Assessments Assigned Yet" : "No Assessments Found"}
              </h3>
              <p className="text-xs text-slate-500 dark:text-slate-400 max-w-sm mx-auto">
                {assignedExams.length === 0
                  ? "Your instructors have not published any new tests right now. When an assessment is published live, it will appear here instantly."
                  : "Try clearing your search query or switching your status filter to view other assessments."}
              </p>
              {(statusFilter !== "all" || searchQuery) && (
                <button
                  type="button"
                  onClick={() => {
                    setStatusFilter("all");
                    setSearchQuery("");
                  }}
                  className="px-4 py-2 rounded-xl bg-blue-600 text-white text-xs font-bold shadow-xs cursor-pointer hover:bg-blue-700 transition-all"
                >
                  Reset Filters
                </button>
              )}
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {filteredExams.map((exam, idx) => {
                const isLive = exam.status === "active";
                const isEnded = exam.status === "ended";
                const hasCompleted = exam.has_submitted;
                const isEven = idx % 2 === 0;

                return (
                  <div
                    key={exam.exam_id}
                    className="bg-white dark:bg-[#111C31] border border-slate-200/90 dark:border-slate-800 rounded-2xl p-4 sm:p-5 shadow-xs space-y-3.5 hover:border-blue-400/60 dark:hover:border-blue-500/60 hover:shadow-sm transition-all flex flex-col justify-between"
                  >
                    <div className="space-y-3">
                      {/* Card Header: Icon + Code + Title + Instructor + Status */}
                      <div className="flex items-start justify-between gap-3">
                        <div className="flex items-start gap-3 min-w-0 flex-1">
                          {/* Colored Document Icon Box (Alternating sky/purple) */}
                          <div
                            className={`w-10 h-10 sm:w-11 sm:h-11 rounded-xl flex items-center justify-center shrink-0 border ${
                              isEven
                                ? "bg-sky-50 dark:bg-sky-950/50 text-sky-600 dark:text-sky-400 border-sky-100 dark:border-sky-900/50"
                                : "bg-purple-50 dark:bg-purple-950/50 text-purple-600 dark:text-purple-400 border-purple-100 dark:border-purple-900/50"
                            }`}
                          >
                            <FileText className="w-5 h-5" />
                          </div>

                          {/* Text block */}
                          <div className="min-w-0 flex-1">
                            <div className="text-[11px] font-mono font-bold tracking-wider text-blue-600 dark:text-blue-400 uppercase">
                              {exam.exam_code}
                            </div>
                            <h3 className="font-bold text-base sm:text-lg text-slate-900 dark:text-white truncate" title={exam.name}>
                              {exam.name}
                            </h3>
                            <div className="flex items-center gap-1.5 text-xs text-slate-500 dark:text-slate-400 mt-0.5 truncate">
                              <User className="w-3.5 h-3.5 shrink-0" />
                              <span className="truncate">{exam.teacher_name || "Instructor"}</span>
                              {(exam.teacher_institution || exam.institution_name) && (
                                <>
                                  <span>•</span>
                                  <span className="truncate text-slate-400">{exam.teacher_institution || exam.institution_name}</span>
                                </>
                              )}
                            </div>
                          </div>
                        </div>

                        {/* Status Badge */}
                        <div className="shrink-0">
                          {hasCompleted ? (
                            <span className="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700 dark:bg-emerald-950/40 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800 flex items-center gap-1">
                              <CheckCircle2 className="w-3.5 h-3.5" />
                              <span>Completed</span>
                            </span>
                          ) : isLive ? (
                            <span className="px-2.5 py-1 rounded-full text-xs font-bold bg-emerald-50 text-emerald-700 dark:bg-emerald-950/40 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800 flex items-center gap-1.5 shadow-2xs">
                              <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
                              <span>Ongoing</span>
                            </span>
                          ) : isEnded ? (
                            <span className="px-2.5 py-1 rounded-full text-xs font-semibold bg-slate-100 text-slate-700 dark:bg-slate-800 dark:text-slate-300 border border-slate-200 dark:border-slate-700 flex items-center gap-1">
                              <Check className="w-3 h-3 stroke-[2.5]" />
                              <span>Ended</span>
                            </span>
                          ) : (
                            <span className="px-2.5 py-1 rounded-full text-xs font-semibold bg-amber-50 text-amber-700 dark:bg-amber-950/40 dark:text-amber-300 border border-amber-200 dark:border-amber-800 flex items-center gap-1">
                              <Clock className="w-3.5 h-3.5" />
                              <span>Upcoming</span>
                            </span>
                          )}
                        </div>
                      </div>

                      {/* Specs Row: Duration, Questions, Total Marks (Value Top, Label Bottom) */}
                      <div className="grid grid-cols-3 gap-2 py-2.5 border-y border-slate-100 dark:border-slate-800/80">
                        <div className="flex items-center gap-2">
                          <Clock className="w-4 h-4 text-purple-500 shrink-0" />
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-slate-900 dark:text-white leading-tight">
                              {exam.duration_minutes ? `${exam.duration_minutes}m` : "Untimed"}
                            </div>
                            <div className="text-[10px] text-slate-400 font-medium">
                              Duration
                            </div>
                          </div>
                        </div>

                        <div className="flex items-center gap-2">
                          <HelpCircle className="w-4 h-4 text-blue-500 shrink-0" />
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-slate-900 dark:text-white leading-tight">
                              {exam.questions_count ?? 0} Qs
                            </div>
                            <div className="text-[10px] text-slate-400 font-medium">
                              Questions
                            </div>
                          </div>
                        </div>

                        <div className="flex items-center gap-2">
                          <Trophy className="w-4 h-4 text-amber-500 shrink-0" />
                          <div className="min-w-0">
                            <div className="text-xs font-bold text-slate-900 dark:text-white leading-tight">
                              {exam.total_marks ?? 50}
                            </div>
                            <div className="text-[10px] text-slate-400 font-medium">
                              Total Marks
                            </div>
                          </div>
                        </div>
                      </div>

                      {/* Passcode Credentials Box with Separate User & Pass Copy Buttons */}
                      {exam.credentials && (
                        <div className="bg-[#F8FAFC] dark:bg-[#15203A] border border-slate-200/80 dark:border-slate-700/80 rounded-xl p-3 space-y-2">
                          <div className="flex items-center gap-1.5 text-xs font-bold text-slate-800 dark:text-slate-200">
                            <Key className="w-3.5 h-3.5 text-blue-600 dark:text-blue-400 rotate-45" />
                            <span>Your Passcode Credentials</span>
                          </div>
                          
                          {/* Username row with copy button */}
                          <div className="flex items-center justify-between text-xs gap-2">
                            <span className="text-slate-500 dark:text-slate-400 font-medium shrink-0">User:</span>
                            <span className="font-mono font-bold text-slate-800 dark:text-slate-200 truncate flex-1 text-right">
                              {exam.credentials.username}
                            </span>
                            <button
                              type="button"
                              onClick={() => copySingleCred("user", exam.exam_id, exam.credentials.username)}
                              className="text-slate-500 hover:text-blue-600 dark:hover:text-blue-400 p-1 rounded-md hover:bg-slate-200/50 dark:hover:bg-slate-700/50 transition-colors cursor-pointer shrink-0"
                              title="Copy Username"
                            >
                              {copiedUserExamId === exam.exam_id ? (
                                <Check className="w-3.5 h-3.5 text-emerald-600" />
                              ) : (
                                <Copy className="w-3.5 h-3.5" />
                              )}
                            </button>
                          </div>

                          {/* Password row with copy button */}
                          <div className="flex items-center justify-between text-xs gap-2">
                            <span className="text-slate-500 dark:text-slate-400 font-medium shrink-0">Pass:</span>
                            <span className="font-mono font-bold text-blue-600 dark:text-blue-400 flex-1 text-right">
                              {exam.credentials.password}
                            </span>
                            <button
                              type="button"
                              onClick={() => copySingleCred("pass", exam.exam_id, exam.credentials.password)}
                              className="text-slate-500 hover:text-blue-600 dark:hover:text-blue-400 p-1 rounded-md hover:bg-slate-200/50 dark:hover:bg-slate-700/50 transition-colors cursor-pointer shrink-0"
                              title="Copy Password"
                            >
                              {copiedPassExamId === exam.exam_id ? (
                                <Check className="w-3.5 h-3.5 text-emerald-600" />
                              ) : (
                                <Copy className="w-3.5 h-3.5" />
                              )}
                            </button>
                          </div>
                        </div>
                      )}

                      {/* Completed Score Badge */}
                      {hasCompleted && exam.submission_score !== null && (
                        <div className="bg-emerald-50/70 dark:bg-emerald-950/30 p-2.5 rounded-xl border border-emerald-200 dark:border-emerald-800/60 flex items-center justify-between text-xs">
                          <span className="text-emerald-800 dark:text-emerald-300 font-semibold">Your Score:</span>
                          <span className="text-sm font-extrabold text-emerald-700 dark:text-emerald-300">
                            {exam.submission_score} / {exam.total_marks} ({exam.submission_percentage}%)
                          </span>
                        </div>
                      )}
                    </div>

                    {/* Action / Status Button */}
                    <div className="pt-2">
                      {hasCompleted ? (
                        <button
                          type="button"
                          onClick={() => {
                            setActivePortalTab("submissions");
                            if (exam.submission_id) loadSubDetail(exam.submission_id);
                          }}
                          className="w-full py-2.5 rounded-xl bg-emerald-50 hover:bg-emerald-100 dark:bg-emerald-950/40 dark:hover:bg-emerald-900/50 text-emerald-700 dark:text-emerald-300 text-xs font-bold flex items-center justify-center gap-1.5 border border-emerald-200 dark:border-emerald-800 transition-all cursor-pointer shadow-2xs"
                        >
                          <Trophy className="w-3.5 h-3.5 text-emerald-600 dark:text-emerald-400" />
                          <span>View Result & Detailed Solutions</span>
                        </button>
                      ) : isLive ? (
                        <a
                          href={isTeacher ? `/exam/${exam.exam_code}?mode=teacher_preview` : `/exam/${exam.exam_code}`}
                          className="w-full py-2.5 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white text-xs font-bold transition-all flex items-center justify-center gap-1.5 shadow-md shadow-blue-600/20 active:scale-95 text-center cursor-pointer"
                        >
                          <Play className="w-3.5 h-3.5 fill-current" />
                          <span>{isTeacher ? "Launch Simulator Preview" : "Enter Exam Room"}</span>
                          <ArrowRight className="w-3.5 h-3.5" />
                        </a>
                      ) : isEnded ? (
                        <div className="w-full py-2.5 rounded-xl bg-slate-50 dark:bg-slate-800/60 text-center text-xs font-medium text-slate-500 dark:text-slate-400 flex items-center justify-center gap-1.5 border border-slate-200/60 dark:border-slate-700/60">
                          <Check className="w-3.5 h-3.5 text-slate-400" />
                          <span>Assessment Window Closed</span>
                        </div>
                      ) : (
                        <div className="w-full py-2.5 rounded-xl bg-amber-50/70 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-900/50 text-center text-xs font-semibold text-amber-800 dark:text-amber-300 flex items-center justify-center gap-1.5">
                          <Clock className="w-3.5 h-3.5" />
                          <span>Starts at {formatLocalizedTime(exam.start_time)}</span>
                        </div>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
          </div>

          {/* Fast Direct Exam Jump Box */}
          <div data-tour="student-direct-code-box" className="p-3 sm:p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-2xs mt-4">
            <div className="flex items-center gap-2.5">
              <div className="p-2 rounded-xl bg-blue-50 text-blue-700 dark:bg-blue-950/60 dark:text-blue-400">
                <FileCode2 className="h-4 w-4" />
              </div>
              <div>
                <div className="text-xs font-bold text-slate-900 dark:text-white">Have a Direct Assessment Code?</div>
                <div className="text-[11px] text-slate-500 dark:text-slate-400">Enter the test code to jump straight into the assessment room</div>
              </div>
            </div>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                if (!directCodeInput.trim()) return;
                const clean = directCodeInput.trim().replace(/^.*\/exam\//, "");
                router.push(isTeacher ? `/exam/${clean}?mode=teacher_preview` : `/exam/${clean}`);
              }}
              className="flex items-center gap-2 w-full sm:w-auto"
            >
              <input
                type="text"
                value={directCodeInput}
                onChange={(e) => setDirectCodeInput(e.target.value)}
                placeholder="e.g. ex-com-1234"
                className="px-3 py-1.5 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-xl text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-1 focus:ring-blue-500 w-full sm:w-44"
              />
              <button
                type="submit"
                className="px-3.5 py-1.5 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-bold transition-all shrink-0 cursor-pointer shadow-xs active:scale-95"
              >
                Join Room
              </button>
            </form>
          </div>

          {/* ═══════ FEATURED HIGH-YIELD TESTS CAROUSEL ═══════ */}
          {assignedExams.length > 0 && (
            <div className="pt-2">
              <FeaturedHighYieldTests
                isTeacher={isTeacher}
                exams={assignedExams.map((e) => ({
                  exam_id: e.exam_id,
                  exam_code: e.exam_code,
                  name: e.name,
                  subject: e.subject_name || e.subject_id || "General",
                  description: e.description,
                  duration_minutes: e.duration_minutes ?? 30,
                  questions_count: e.questions_count ?? 0,
                  total_marks: e.total_marks ?? 0,
                  status: e.status as "active" | "scheduled" | "ended",
                  difficulty: e.difficulty ?? "medium",
                  access_type: e.has_submitted ? "enrolled" : (e.is_paid === false ? "free" : "enrolled"),
                  has_submitted: e.has_submitted,
                  submission_percentage: e.submission_percentage,
                  is_paid: e.is_paid,
                }))}
                onStartTest={(examCode) => {
                  const found = assignedExams.find((e) => e.exam_code === examCode);
                  if (found?.has_submitted && found?.submission_id) {
                    setActivePortalTab("submissions");
                    loadSubDetail(found.submission_id);
                  } else {
                    window.location.href = isTeacher
                      ? `/exam/${examCode}?mode=teacher_preview`
                      : `/exam/${examCode}`;
                  }
                }}
              />
            </div>
          )}
        </div>
      )}

      {/* ═══════ SECTION: MOCK TEST LIBRARY & PRACTICE ═══════ */}
      {activePortalTab === "mock-tests" && (
        <div data-tour="student-mock-tests-panel">
          <MockTestLibrary />
        </div>
      )}

      {/* ═══════ SECTION: CAMPUS PLACEMENT TESTS ═══════ */}
      {activePortalTab === "company-tests" && (
        <div data-tour="student-company-tests-panel">
          <CompanyPlacementTests />
        </div>
      )}

      {/* ═══════ SECTION: STUDY MATERIALS & PLACEMENT NOTES ═══════ */}
      {activePortalTab === "study-materials" && (
        <div data-tour="student-study-materials-panel">
          <Suspense fallback={<div className="p-12 text-center text-xs text-slate-400">Loading study materials...</div>}>
            <StudyMaterialContent embedded />
          </Suspense>
        </div>
      )}

      {/* ═══════ SECTION: CURATED QUESTION BANK PRACTICE ═══════ */}
      {activePortalTab === "question-bank" && (
        <div data-tour="student-question-bank-panel">
          <QuestionBankPractice />
        </div>
      )}

      {/* ═══════ SECTION: GROUP CHAT & CLASSROOMS ═══════ */}
      {activePortalTab === "classrooms" && (
        <div data-tour="student-classrooms-panel">
          <ClassroomWorkspace initialTab="chat" />
        </div>
      )}

      {/* ═══════ SECTION 2: SUBMISSIONS & PERFORMANCE BREAKDOWN ═══════ */}
      {activePortalTab === "submissions" && (
        <div data-tour="student-submissions-panel">
        {submissions.length === 0 ? (
          <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-12 text-center space-y-3">
            <BookOpen className="h-10 w-10 text-[#64748B] mx-auto opacity-50" />
            <h3 className="font-bold text-base text-[#111827] dark:text-[#F1F5F9]">No Quiz Attempts Recorded Yet</h3>
            <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] max-w-sm mx-auto">
              When you complete an assessment or exam, your quiz-by-quiz performance summary, grade breakdown, and learning recommendations will appear here automatically.
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            
            {/* ═══════ LEFT: QUIZ-WISE ATTEMPTS LIST ═══════ */}
            <div className={`lg:col-span-4 space-y-3 ${mobileViewingDetail ? "hidden lg:block" : "block"}`}>
              <div className="flex items-center justify-between px-1">
                <h2 className="text-xs font-bold text-[#64748B] dark:text-[#A3B1C6] uppercase tracking-wider">
                  Completed Quizzes ({submissions.length})
                </h2>
                <span className="text-[11px] text-[#64748B] dark:text-[#A3B1C6]">Select to inspect</span>
              </div>

              <div className="space-y-2.5">
                {submissions.map((sub) => {
                  const isSelected = sub.id === selectedSubId;
                  const isPassed = (sub.percentage || 0) >= 50;
                  return (
                    <button
                      key={sub.id}
                      onClick={() => loadSubDetail(sub.id)}
                      className={`w-full text-left p-4 rounded-xl border transition-all text-xs space-y-2.5 cursor-pointer ${
                        isSelected
                          ? "bg-[#EFF6FF] border-[#2563EB] shadow-xs dark:bg-[#172B4D] dark:border-[#3B82F6]"
                          : "bg-white dark:bg-[#111C31] border-[#E2E8F0] dark:border-[#263449] hover:border-[#2563EB]/50 hover:bg-[#F8FAFC] dark:hover:bg-[#17243A]"
                      }`}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div>
                          <div className="font-bold text-[#111827] dark:text-[#F1F5F9] text-xs line-clamp-1">
                            {sub.exam_name || "Assessment"}
                          </div>
                          {sub.student_name && isTeacher && (
                            <div className="text-[11px] font-semibold text-[#1E3A8A] dark:text-[#60A5FA] mt-0.5 flex items-center gap-1">
                              <User className="h-3 w-3" />
                              <span>{sub.student_name} {sub.roll_number ? `(${sub.roll_number})` : ""}</span>
                            </div>
                          )}
                          {sub.teacher_name && !isTeacher && (
                            <div className="text-[11px] font-medium text-[#475569] dark:text-[#94A3B8] mt-0.5 flex items-center gap-1.5 flex-wrap">
                              <span className="font-semibold text-[#1E293B] dark:text-[#E2E8F0]">Teacher: {sub.teacher_name}</span>
                              {sub.institution_name && (
                                <span>• {sub.institution_name}</span>
                              )}
                              {sub.class_name && (
                                <span>• {sub.class_name}{sub.section ? ` (${sub.section})` : ""}</span>
                              )}
                            </div>
                          )}
                          <div className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] mt-0.5 flex items-center gap-1.5 font-mono">
                            <Calendar className="h-3 w-3" />
                            <span>{sub.submitted_at ? formatLocalizedDate(sub.submitted_at, { month: "short", day: "numeric", year: "numeric" }) : "Recent"}</span>
                          </div>
                        </div>
                        <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold shrink-0 ${
                          isPassed 
                            ? "bg-emerald-50 text-emerald-700 dark:bg-emerald-950/40 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800" 
                            : "bg-rose-50 text-rose-700 dark:bg-rose-950/40 dark:text-rose-300 border border-rose-200 dark:border-rose-800"
                        }`}>
                          {isPassed ? "PASSED" : "FAILED"}
                        </span>
                      </div>

                      <div className="flex items-center justify-between pt-2 border-t border-[#E2E8F0]/60 dark:border-[#263449]">
                        <div className="flex items-center gap-1.5">
                          <span className="text-[11px] text-[#64748B]">Score:</span>
                          <span className="font-bold text-[#111827] dark:text-[#F1F5F9]">
                            {sub.score} / {sub.max_score}
                          </span>
                        </div>
                        <div className="flex items-center gap-2">
                          <a
                            href={`${API_V1}/reports/submission-detail/${sub.id}/printable`}
                            target="_blank"
                            rel="noreferrer"
                            onClick={(e) => e.stopPropagation()}
                            className="p-1 rounded-md text-[#64748B] hover:text-[#2563EB] hover:bg-[#F1F5F9] dark:hover:bg-[#17243A] transition-all"
                            title="Print / View Official Student Response Sheet"
                          >
                            <FileText className="h-3.5 w-3.5" />
                          </a>
                          <div className="font-extrabold text-sm text-[#2563EB] dark:text-[#60A5FA]">
                            {sub.percentage}%
                          </div>
                        </div>
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* ═══════ RIGHT: DEDICATED QUIZ PERFORMANCE SUMMARY ═══════ */}
            <div className={`lg:col-span-8 ${mobileViewingDetail ? "block" : "hidden lg:block"}`}>
              {loadingDetail ? (
                <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-16 text-center space-y-3">
                  <div className="w-8 h-8 border-2 border-[#2563EB] border-t-transparent rounded-full animate-spin mx-auto" />
                  <p className="text-xs text-[#64748B] font-medium">Loading Quiz Evaluation & Breakdown...</p>
                </div>
              ) : selectedSubDetail ? (
                <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-4 sm:p-6 shadow-xs space-y-5 sm:space-y-6">
                  
                  {/* Mobile Back to List Button */}
                  <div className="lg:hidden pb-3 border-b border-[#E2E8F0] dark:border-[#263449]">
                    <button
                      type="button"
                      onClick={() => setMobileViewingDetail(false)}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-[#E2E8F0] dark:border-[#263449] bg-[#F8FAFC] dark:bg-[#0B1120] text-xs font-semibold text-[#64748B] hover:text-[#111827] cursor-pointer"
                    >
                      <ArrowLeft className="h-3.5 w-3.5" />
                      <span>Back</span>
                    </button>
                  </div>

                  {/* Quiz Header & Score Card */}
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-[#E2E8F0] dark:border-[#263449]">
                    <div>
                      <div className="flex flex-wrap items-center gap-2">
                        <span className="text-[10px] font-mono font-semibold uppercase tracking-wider text-[#64748B] dark:text-[#A3B1C6]">
                          Code: {selectedSubDetail.exam_code || "EXAM"}
                        </span>
                        
                        {/* Certificate Button */}
                        <a
                          href={`${API_V1}/reports/submissions/${selectedSubDetail.submission_id}/certificate-html${effectiveToken ? `?token=${encodeURIComponent(effectiveToken)}` : ""}`}
                          target="_blank"
                          rel="noreferrer"
                          className="inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-amber-500/15 text-amber-800 dark:text-amber-300 border border-amber-500/30 hover:bg-amber-500/25 transition-all shadow-2xs"
                          title="Generate & Download Official Certificate of Completion (PDF)"
                        >
                          <Trophy className="h-3 w-3 text-amber-600" />
                          <span>Official Certificate</span>
                          <ExternalLink className="h-2.5 w-2.5" />
                        </a>

                        {/* Report Card Button */}
                        <a
                          href={`${API_V1}/reports/submissions/${selectedSubDetail.submission_id}/report-card-html${effectiveToken ? `?token=${encodeURIComponent(effectiveToken)}` : ""}`}
                          target="_blank"
                          rel="noreferrer"
                          className="inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-blue-500/15 text-blue-800 dark:text-blue-300 border border-blue-500/30 hover:bg-blue-500/25 transition-all shadow-2xs"
                          title="Print Itemized Candidate Scorecard (PDF)"
                        >
                          <FileText className="h-3 w-3 text-blue-600" />
                          <span>Diagnostic Scorecard</span>
                          <ExternalLink className="h-2.5 w-2.5" />
                        </a>
                      </div>
                      <h2 className="text-lg font-bold text-[#111827] dark:text-[#F1F5F9] mt-0.5">
                        {selectedSubDetail.exam_name}
                      </h2>
                    </div>

                    <div className="flex flex-wrap items-center gap-2.5 sm:gap-3 bg-[#F1F5F9] dark:bg-[#17243A] px-3.5 sm:px-4 py-2 sm:py-2.5 rounded-xl border border-[#E2E8F0] dark:border-[#263449] self-start sm:self-auto">
                      <div>
                        <div className="text-[10px] text-[#64748B] uppercase font-bold">Earned Score</div>
                        <div className="text-xl font-extrabold text-[#2563EB] dark:text-[#60A5FA]">
                          {selectedSubDetail.score} <span className="text-xs font-normal text-[#64748B]">/ {selectedSubDetail.max_score}</span>
                        </div>
                      </div>
                      <div className="h-8 w-px bg-[#E2E8F0] dark:bg-[#263449] hidden xs:block" />
                      <div>
                        <div className="text-[10px] text-[#64748B] uppercase font-bold">Accuracy</div>
                        <div className="text-xl font-extrabold text-[#111827] dark:text-[#F1F5F9]">
                          {selectedSubDetail.percentage}%
                        </div>
                      </div>
                      {selectedSubDetail.rank && (
                        <>
                          <div className="h-8 w-px bg-[#E2E8F0] dark:bg-[#263449] hidden xs:block" />
                          <div>
                            <div className="text-[10px] text-[#64748B] uppercase font-bold">Class Rank</div>
                            <div className="text-xl font-extrabold text-amber-600 dark:text-amber-400">
                              #{selectedSubDetail.rank}
                            </div>
                          </div>
                        </>
                      )}
                    </div>
                  </div>

                  {/* AI Learning Critique & Roadmap */}
                  {selectedSubDetail.ai_feedback && (
                    <div className="bg-amber-500/10 border border-amber-500/20 rounded-xl p-3.5 sm:p-4 space-y-1.5">
                      <div className="flex items-center gap-2 text-xs font-bold text-amber-800 dark:text-amber-300">
                        <Sparkles className="h-4 w-4 text-[#2563EB] shrink-0" />
                        <span>AI Learning Diagnosis & Recommendations</span>
                      </div>
                      <p className="text-xs text-amber-900 dark:text-amber-200/90 leading-relaxed pl-2 sm:pl-6">
                        {selectedSubDetail.ai_feedback}
                      </p>
                    </div>
                  )}

                  {/* Navigation Tabs (Questions / Topics / Leaderboard) */}
                  <div className="flex gap-2 border-b border-[#E2E8F0] dark:border-[#263449] pb-2 overflow-x-auto scrollbar-none touch-pan-x flex-nowrap">
                    <button
                      onClick={() => setActiveViewTab("questions")}
                      className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 shrink-0 whitespace-nowrap cursor-pointer ${
                        activeViewTab === "questions"
                          ? "bg-[#EFF6FF] text-[#1E3A8A] dark:bg-[#172B4D] dark:text-[#60A5FA]"
                          : "text-[#64748B] hover:text-[#111827] dark:hover:text-[#F1F5F9]"
                      }`}
                    >
                      <HelpCircle className="h-3.5 w-3.5" />
                      <span className="sm:hidden">Questions</span>
                      <span className="hidden sm:inline">Question-by-Question Review</span>
                    </button>

                    <button
                      onClick={() => setActiveViewTab("topics")}
                      className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 shrink-0 whitespace-nowrap cursor-pointer ${
                        activeViewTab === "topics"
                          ? "bg-[#EFF6FF] text-[#1E3A8A] dark:bg-[#172B4D] dark:text-[#60A5FA]"
                          : "text-[#64748B] hover:text-[#111827] dark:hover:text-[#F1F5F9]"
                      }`}
                    >
                      <BarChart3 className="h-3.5 w-3.5" />
                      <span className="sm:hidden">Topics</span>
                      <span className="hidden sm:inline">Topic Mastery Breakdown</span>
                    </button>

                    <button
                      onClick={() => setActiveViewTab("leaderboard")}
                      className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1.5 shrink-0 whitespace-nowrap cursor-pointer ${
                        activeViewTab === "leaderboard"
                          ? "bg-[#EFF6FF] text-[#1E3A8A] dark:bg-[#172B4D] dark:text-[#60A5FA]"
                          : "text-[#64748B] hover:text-[#111827] dark:hover:text-[#F1F5F9]"
                      }`}
                    >
                      <Trophy className="h-3.5 w-3.5" />
                      <span className="sm:hidden">Leaderboard</span>
                      <span className="hidden sm:inline">Cohort Leaderboard</span>
                    </button>
                  </div>

                  {/* ══════ TAB 1: QUESTION-BY-QUESTION REVIEW ══════ */}
                  {activeViewTab === "questions" && (
                    <div className="space-y-4">
                      {selectedSubDetail.questions && selectedSubDetail.questions.length > 0 ? (
                        selectedSubDetail.questions.map((q: any, idx: number) => {
                          const isCorrect = q.is_correct;
                          return (
                            <div
                              key={idx}
                              className={`p-3.5 sm:p-4 rounded-xl border transition-all text-xs space-y-3 ${
                                isCorrect
                                  ? "bg-emerald-50/20 border-emerald-200 dark:border-emerald-800/40"
                                  : "bg-rose-50/20 border-rose-200 dark:border-rose-800/40"
                              }`}
                            >
                              <div className="flex items-start justify-between gap-3">
                                <div className="space-y-1">
                                  <div className="flex items-center gap-2">
                                    <span className="font-bold text-[#64748B] dark:text-[#A3B1C6]">Q{idx + 1}.</span>
                                    <span className="text-[10px] uppercase font-bold tracking-wider px-1.5 py-0.5 rounded bg-[#F1F5F9] dark:bg-[#17243A] text-[#64748B] dark:text-[#A3B1C6]">
                                      {q.question_type || "MCQ"}
                                    </span>
                                  </div>
                                  <div className="font-semibold text-xs sm:text-sm text-[#111827] dark:text-[#F1F5F9] leading-relaxed">
                                    <MathText text={q.question_text || q.text || ""} />
                                  </div>
                                </div>

                                <span className={`px-2 py-0.5 rounded text-[10px] font-bold shrink-0 ${
                                  isCorrect
                                    ? "bg-emerald-100 text-emerald-800 dark:bg-emerald-950/60 dark:text-emerald-300"
                                    : "bg-rose-100 text-rose-800 dark:bg-rose-950/60 dark:text-rose-300"
                                }`}>
                                  {isCorrect ? `+${q.awarded_marks ?? q.marks ?? 1} Marks` : `0 / ${q.marks ?? 1} Marks`}
                                </span>
                              </div>

                              {/* Options Breakdown with KaTeX */}
                              {q.options && typeof q.options === "object" && Object.keys(q.options).length > 0 && (
                                <div className="space-y-1.5 pl-2 sm:pl-6">
                                  {Object.entries(q.options).map(([optKey, optVal]: [string, any]) => {
                                    const isUserChoice = String(q.user_answer) === optKey;
                                    const isActualCorrect = String(q.correct_answer) === optKey;
                                    
                                    return (
                                      <div
                                        key={optKey}
                                        className={`p-2 rounded-lg border text-xs flex flex-col sm:flex-row sm:items-center justify-between gap-1 sm:gap-2 ${
                                          isActualCorrect
                                            ? "bg-emerald-100/60 dark:bg-emerald-950/60 border-emerald-300 dark:border-emerald-700 text-emerald-900 dark:text-emerald-200 font-semibold"
                                            : isUserChoice
                                            ? "bg-rose-100/60 dark:bg-rose-950/60 border-rose-300 dark:border-rose-700 text-rose-900 dark:text-rose-200"
                                            : "bg-white/60 dark:bg-[#111C31]/60 border-[#E2E8F0] dark:border-[#263449] text-[#64748B] dark:text-[#A3B1C6]"
                                        }`}
                                      >
                                        <div className="flex items-center gap-2">
                                          <span className="font-mono font-bold uppercase">{optKey}.</span>
                                          <span><MathText text={String(optVal)} /></span>
                                        </div>
                                        <div className="text-[10px] font-bold self-end sm:self-auto shrink-0">
                                          {isActualCorrect && <span className="text-emerald-700 dark:text-emerald-300">✓ Correct Answer</span>}
                                          {isUserChoice && !isActualCorrect && <span className="text-rose-700 dark:text-rose-300">✗ Your Choice</span>}
                                        </div>
                                      </div>
                                    );
                                  })}
                                </div>
                              )}

                              {/* Subjective / Written Response Display */}
                              {(!q.options || (typeof q.options === "object" && Object.keys(q.options).length === 0)) && (
                                <div className="space-y-2 pl-2 sm:pl-6">
                                  <div className="p-3 rounded-lg bg-[#F8FAFC] dark:bg-[#0B1120] border border-[#E2E8F0] dark:border-[#263449] space-y-1">
                                    <div className="text-[10px] font-bold uppercase text-[#64748B] dark:text-[#A3B1C6]">Your Written Response:</div>
                                    <div className="text-xs text-[#111827] dark:text-[#F1F5F9] whitespace-pre-wrap">
                                      <MathText text={String(q.user_answer_text || q.user_answer || "No response provided.")} />
                                    </div>
                                  </div>
                                  {q.ai_feedback && (
                                    <div className="p-3 rounded-lg bg-amber-50 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-900 text-amber-900 dark:text-amber-200 text-xs">
                                      <b className="text-[10px] uppercase block mb-0.5">AI Evaluator Feedback:</b>
                                      {q.ai_feedback}
                                    </div>
                                  )}
                                </div>
                              )}

                              {/* Explanation / Critique with KaTeX */}
                              {q.explanation && (
                                <div className="pl-2 sm:pl-6 pt-1 text-[11px] text-[#64748B] dark:text-[#A3B1C6] leading-relaxed border-t border-[#E2E8F0]/40 dark:border-[#263449]/60">
                                  <span className="font-semibold text-[#111827] dark:text-[#F1F5F9]">Explanation: </span>
                                  <MathText text={q.explanation} />
                                </div>
                              )}
                            </div>
                          );
                        })
                      ) : (
                        <div className="py-8 text-center text-[#64748B] text-xs">
                          Question breakdown is not available for this record.
                        </div>
                      )}
                    </div>
                  )}

                  {/* ══════ TAB 2: TOPIC MASTERY BREAKDOWN ══════ */}
                  {activeViewTab === "topics" && (
                    <div className="space-y-4">
                      {selectedSubDetail.topic_analysis && Object.keys(selectedSubDetail.topic_analysis).length > 0 ? (
                        <div className="space-y-3">
                          {Object.entries(selectedSubDetail.topic_analysis).map(([topicName, tdata]: [string, any]) => {
                            const acc = tdata.accuracy ?? 0;
                            return (
                              <div key={topicName} className="p-4 rounded-xl bg-[#F8FAFC] dark:bg-[#17243A]/60 border border-[#E2E8F0] dark:border-[#263449] space-y-2">
                                <div className="flex items-center justify-between text-xs">
                                  <span className="font-semibold text-[#111827] dark:text-[#F1F5F9]">{topicName}</span>
                                  <span className="font-bold text-[#2563EB] dark:text-[#60A5FA]">{acc}% Accuracy</span>
                                </div>
                                <div className="w-full bg-[#E2E8F0] dark:bg-[#263449] h-2 rounded-full overflow-hidden">
                                  <div
                                    className={`h-full rounded-full transition-all ${
                                      acc >= 75 ? "bg-emerald-500" : acc >= 50 ? "bg-amber-500" : "bg-rose-500"
                                    }`}
                                    style={{ width: `${Math.min(100, Math.max(0, acc))}%` }}
                                  />
                                </div>
                                <div className="flex justify-between text-[10px] text-[#64748B] dark:text-[#A3B1C6]">
                                  <span>{tdata.correct || 0} of {tdata.total || 0} questions correct</span>
                                  <span>{acc >= 75 ? "Mastered" : acc >= 50 ? "Developing" : "Needs Review"}</span>
                                </div>
                              </div>
                            );
                          })}
                        </div>
                      ) : (
                        <div className="py-8 text-center text-[#64748B] text-xs">
                          Topic analysis is not available for this exam.
                        </div>
                      )}
                    </div>
                  )}

                  {/* ══════ TAB 3: LEADERBOARD ══════ */}
                  {activeViewTab === "leaderboard" && (
                    <div className="space-y-3">
                      <div className="divide-y divide-[#E2E8F0] dark:divide-[#263449] border border-[#E2E8F0] dark:border-[#263449] rounded-xl overflow-hidden">
                        {leaderboard.length === 0 ? (
                          <div className="p-8 text-center text-xs text-[#64748B]">No leaderboard data available.</div>
                        ) : (
                          leaderboard.map((lb: any, idx: number) => {
                            const isMe = lb.student_name === fullName || lb.name === fullName;
                            return (
                              <div
                                key={idx}
                                className={`p-3 flex items-center justify-between text-xs transition-colors ${
                                  isMe 
                                    ? "bg-[#EFF6FF] dark:bg-[#172B4D] font-semibold" 
                                    : "bg-white dark:bg-[#111C31] hover:bg-[#F8FAFC] dark:hover:bg-[#17243A]"
                                }`}
                              >
                                <div className="flex items-center gap-3">
                                  <span className={`w-6 h-6 rounded-full flex items-center justify-center text-[11px] font-bold ${
                                    idx === 0 ? "bg-amber-100 text-amber-800" : idx === 1 ? "bg-slate-200 text-slate-700" : idx === 2 ? "bg-amber-700/20 text-amber-900" : "text-[#64748B]"
                                  }`}>
                                    {idx + 1}
                                  </span>
                                  <span className="text-[#111827] dark:text-[#F1F5F9]">
                                    {lb.student_name || lb.name || "Candidate"} {isMe && "(You)"}
                                  </span>
                                </div>
                                <span className="font-bold text-[#2563EB] dark:text-[#60A5FA]">
                                  {lb.percentage || lb.score}%
                                </span>
                              </div>
                            );
                          })
                        )}
                      </div>
                    </div>
                  )}

                </div>
              ) : null}
            </div>

          </div>
        )}
        </div>
      )}

      {/* ═══════ PORTAL TAB 3: LEARNING TRENDS & MASTERY ═══════ */}
      {activePortalTab === "progress" && (
        <div data-tour="student-progress-panel" className="space-y-6 animate-fadeIn">
          {/* Summary Banner */}
          <div className="bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-5 space-y-4 shadow-sm">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <h2 className="text-base font-bold text-[#111827] dark:text-[#F1F5F9] flex items-center gap-2">
                  <TrendingUp className="h-5 w-5 text-[#2563EB]" />
                  <span>Performance & Topic Mastery Diagnosis</span>
                </h2>
                <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] mt-0.5">
                  AI-driven analytics analyzing score trajectories and subject area proficiency.
                </p>
              </div>

              {progressData?.average_percentage && (
                <div className="bg-[#EFF6FF] dark:bg-[#172B4D] text-[#1E3A8A] dark:text-[#60A5FA] px-4 py-2 rounded-xl text-center shrink-0 border border-[#2563EB]/20">
                  <div className="text-[10px] font-bold uppercase tracking-wider">Overall Mastery</div>
                  <div className="text-xl font-extrabold">{progressData.average_percentage}%</div>
                </div>
              )}
            </div>

            {/* Strengths & Weaknesses Callouts */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
              <div className="bg-emerald-50/50 dark:bg-emerald-950/20 border border-emerald-200 dark:border-emerald-800 rounded-xl p-4 space-y-2">
                <div className="flex items-center gap-2 text-xs font-bold text-emerald-800 dark:text-emerald-300">
                  <CheckCircle2 className="h-4 w-4 text-emerald-600" />
                  <span>Topic Strengths</span>
                </div>
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {progressData?.strength_topics?.length > 0 ? (
                    progressData.strength_topics.map((st: string, idx: number) => (
                      <span key={idx} className="px-2.5 py-1 bg-emerald-100 dark:bg-emerald-900/40 text-emerald-800 dark:text-emerald-200 rounded-md text-xs font-medium">
                        {st}
                      </span>
                    ))
                  ) : (
                    <span className="text-xs text-emerald-700 dark:text-emerald-400">Complete more quizzes to identify strengths.</span>
                  )}
                </div>
              </div>

              <div className="bg-amber-50/50 dark:bg-amber-950/20 border border-amber-200 dark:border-amber-800 rounded-xl p-4 space-y-2">
                <div className="flex items-center gap-2 text-xs font-bold text-amber-800 dark:text-amber-300">
                  <AlertCircle className="h-4 w-4 text-amber-600" />
                  <span>Recommended Focus Areas</span>
                </div>
                <div className="flex flex-wrap gap-1.5 pt-1">
                  {progressData?.weak_topics?.length > 0 ? (
                    progressData.weak_topics.map((wt: string, idx: number) => (
                      <span key={idx} className="px-2.5 py-1 bg-amber-100 dark:bg-amber-900/40 text-amber-800 dark:text-amber-200 rounded-md text-xs font-medium">
                        {wt}
                      </span>
                    ))
                  ) : (
                    <span className="text-xs text-amber-700 dark:text-amber-400">No weak topics detected. Great job!</span>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Charts Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Score History Line Chart */}
            <div className="bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-5 space-y-4 shadow-sm">
              <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9] flex items-center gap-2">
                <BarChart3 className="h-4 w-4 text-[#2563EB]" />
                <span>Score Trajectory Over Time</span>
              </h3>
              <div className="h-64 w-full pt-2">
                {progressData?.score_trend?.length > 0 ? (
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={progressData.score_trend}>
                      <XAxis dataKey="date" stroke="#64748B" fontSize={11} />
                      <YAxis domain={[0, 100]} stroke="#64748B" fontSize={11} />
                      <Tooltip contentStyle={{ backgroundColor: '#111C31', borderRadius: '8px', color: '#F1F5F9', border: '1px solid #263449', fontSize: '12px' }} />
                      <Line type="monotone" dataKey="percentage" stroke="#2563EB" strokeWidth={3} dot={{ r: 5 }} />
                    </LineChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="h-full flex items-center justify-center text-xs text-[#64748B]">
                    No submission trend history recorded yet.
                  </div>
                )}
              </div>
            </div>

            {/* Topic Mastery Radar Chart */}
            <div className="bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-5 space-y-4 shadow-sm">
              <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9] flex items-center gap-2">
                <Target className="h-4 w-4 text-[#2563EB]" />
                <span>Topic Mastery Breakdown (%)</span>
              </h3>
              <div className="h-64 w-full pt-2">
                {progressData?.topic_mastery?.length > 0 ? (
                  <ResponsiveContainer width="100%" height="100%">
                    <RadarChart data={progressData.topic_mastery}>
                      <PolarGrid stroke="#E2E8F0" />
                      <PolarAngleAxis dataKey="topic" stroke="#64748B" fontSize={10} />
                      <Radar name="Accuracy" dataKey="accuracy" stroke="#2563EB" fill="#2563EB" fillOpacity={0.4} />
                      <Tooltip contentStyle={{ backgroundColor: '#111C31', borderRadius: '8px', color: '#F1F5F9', border: '1px solid #263449', fontSize: '12px' }} />
                    </RadarChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="h-full flex items-center justify-center text-xs text-[#64748B]">
                    Complete assessments to generate topic mastery breakdown.
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ═══════ PORTAL TAB 4: MY CERTIFICATES ═══════ */}
      {activePortalTab === "certificates" && (
        <div data-tour="student-certificates-panel" className="space-y-6 animate-fadeIn">
          {/* Header Banner */}
          <div className="bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl p-5 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="p-3 bg-amber-50 dark:bg-amber-950/40 text-amber-600 dark:text-amber-400 rounded-2xl shrink-0">
                <Award className="h-6 w-6" />
              </div>
              <div>
                <h2 className="text-base font-bold text-[#111827] dark:text-[#F1F5F9]">
                  My Verified Passing Certificates
                </h2>
                <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] mt-0.5">
                  Official accredited certificates with permanent cryptographic QR verification.
                </p>
              </div>
            </div>

            <button
              onClick={fetchCertificates}
              disabled={loadingCertificates}
              className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-800 text-xs font-semibold text-slate-700 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800 cursor-pointer self-start sm:self-auto"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${loadingCertificates ? "animate-spin" : ""}`} />
              <span>Refresh</span>
            </button>
          </div>

          {/* Certificate Cards Grid */}
          {loadingCertificates ? (
            <div className="p-12 text-center bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl">
              <RefreshCw className="w-6 h-6 mx-auto text-blue-600 animate-spin mb-2" />
              <p className="text-xs text-slate-500">Loading your certificates...</p>
            </div>
          ) : certificates.length === 0 ? (
            <div className="p-12 text-center bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl space-y-3">
              <div className="w-14 h-14 mx-auto rounded-full bg-amber-50 dark:bg-amber-950/40 text-amber-600 flex items-center justify-center">
                <Award className="w-7 h-7" />
              </div>
              <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9]">
                No Certificates Earned Yet
              </h3>
              <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] max-w-md mx-auto">
                Passing certificates will automatically appear here once you successfully clear teacher assessments or competitive company placement tests with passing marks.
              </p>
              <button
                onClick={() => setActivePortalTab("assigned")}
                className="mt-2 inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-blue-600 text-white text-xs font-bold shadow-xs hover:bg-blue-700 cursor-pointer"
              >
                <span>View Assigned Tests</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {certificates.map((cert) => (
                <div
                  key={cert.id}
                  className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl p-5 shadow-xs flex flex-col justify-between space-y-4 hover:shadow-md hover:border-blue-400 transition-all relative overflow-hidden group"
                >
                  <div className="space-y-3">
                    {/* Top Badges */}
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono text-[10px] font-bold px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 border border-slate-200 dark:border-slate-700">
                        {cert.certificate_code}
                      </span>
                      {cert.is_revoked ? (
                        <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-rose-100 text-rose-700 dark:bg-rose-950 dark:text-rose-300">
                          Revoked
                        </span>
                      ) : (
                        <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300 flex items-center gap-1">
                          <CheckCircle2 className="w-3 h-3" />
                          <span>Verified</span>
                        </span>
                      )}
                    </div>

                    {/* Title & Institute */}
                    <div>
                      <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9] line-clamp-2">
                        {cert.exam_name_snapshot}
                      </h3>
                      <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] mt-0.5 flex items-center gap-1 truncate">
                        <Building2 className="w-3.5 h-3.5 shrink-0 text-slate-400" />
                        <span className="truncate">{cert.institute_name_snapshot || "Testora Academy"}</span>
                      </p>
                    </div>

                    {/* Score / Grade Snapshot */}
                    <div className="flex items-center gap-2 pt-1">
                      {cert.percentage_snapshot !== null && (
                        <span className="px-2 py-1 rounded-lg text-xs font-extrabold bg-blue-50 text-blue-700 dark:bg-blue-950/60 dark:text-blue-300 border border-blue-200 dark:border-blue-900/60">
                          {cert.percentage_snapshot}%
                        </span>
                      )}
                      {cert.grade_snapshot && (
                        <span className="px-2 py-1 rounded-lg text-xs font-extrabold bg-amber-50 text-amber-700 dark:bg-amber-950/60 dark:text-amber-300 border border-amber-200 dark:border-amber-900/60">
                          Grade {cert.grade_snapshot}
                        </span>
                      )}
                      {cert.issue_date && (
                        <span className="text-[11px] text-slate-500 ml-auto">
                          {formatLocalizedDate(cert.issue_date)}
                        </span>
                      )}
                    </div>
                  </div>

                  {/* Actions Bar */}
                  <div className="pt-3 border-t border-slate-100 dark:border-slate-800 flex items-center gap-2">
                    <a
                      href={`${API_V1}/certificates/download/${cert.id}${effectiveToken ? `?token=${encodeURIComponent(effectiveToken)}` : ""}`}
                      download={`Testora_Certificate_${cert.certificate_code || cert.id}.pdf`}
                      className="flex-1 inline-flex items-center justify-center gap-1.5 py-2 px-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold shadow-xs cursor-pointer transition-all active:scale-95"
                    >
                      <Download className="w-3.5 h-3.5" />
                      <span>Download PDF</span>
                    </a>

                    <a
                      href={`${API_V1}/certificates/download/${cert.id}?inline=1${effectiveToken ? `&token=${encodeURIComponent(effectiveToken)}` : ""}`}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="p-2 rounded-xl border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer transition-colors"
                      title="View / Print Certificate in Browser"
                    >
                      <FileText className="w-4 h-4" />
                    </a>

                    <button
                      type="button"
                      onClick={() => {
                        const url = `${window.location.origin}/verify-certificate/${cert.certificate_code || cert.verification_token}`;
                        navigator.clipboard.writeText(url);
                        setCopiedCertId(cert.id);
                        setTimeout(() => setCopiedCertId(null), 2000);
                      }}
                      className="p-2 rounded-xl border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer transition-colors"
                      title="Copy Public Verification Link"
                    >
                      {copiedCertId === cert.id ? (
                        <Check className="w-4 h-4 text-emerald-500" />
                      ) : (
                        <ExternalLink className="w-4 h-4" />
                      )}
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Fast Direct Exam Jump Box */}
          <div className="p-3 sm:p-3.5 bg-white dark:bg-[#111C31] rounded-2xl border border-slate-200 dark:border-slate-800 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-2xs mt-4">
            <div className="flex items-center gap-2.5">
              <div className="p-2 rounded-xl bg-blue-50 text-blue-700 dark:bg-blue-950/60 dark:text-blue-400">
                <FileCode2 className="h-4 w-4" />
              </div>
              <div>
                <div className="text-xs font-bold text-slate-900 dark:text-white">Have a Direct Assessment Code?</div>
                <div className="text-[11px] text-slate-500 dark:text-slate-400">Enter the test code to jump straight into the assessment room</div>
              </div>
            </div>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                if (!directCodeInput.trim()) return;
                const clean = directCodeInput.trim().replace(/^.*\/exam\//, "");
                router.push(isTeacher ? `/exam/${clean}?mode=teacher_preview` : `/exam/${clean}`);
              }}
              className="flex items-center gap-2 w-full sm:w-auto"
            >
              <input
                type="text"
                value={directCodeInput}
                onChange={(e) => setDirectCodeInput(e.target.value)}
                placeholder="e.g. ex-com-1234"
                className="px-3 py-1.5 bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 rounded-xl text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-1 focus:ring-blue-500 w-full sm:w-44"
              />
              <button
                type="submit"
                className="px-3.5 py-1.5 bg-blue-600 hover:bg-blue-700 text-white rounded-xl text-xs font-bold transition-all shrink-0 cursor-pointer shadow-xs active:scale-95"
              >
                Join Room
              </button>
            </form>
          </div>

          {/* ═══════ FEATURED HIGH-YIELD TESTS CAROUSEL ═══════ */}
          {assignedExams.length > 0 && (
            <div className="pt-2">
              <FeaturedHighYieldTests
                isTeacher={isTeacher}
                exams={assignedExams.map((e) => ({
                  exam_id: e.exam_id,
                  exam_code: e.exam_code,
                  name: e.name,
                  subject: e.subject_name || e.subject_id || "General",
                  description: e.description,
                  duration_minutes: e.duration_minutes ?? 30,
                  questions_count: e.questions_count ?? 0,
                  total_marks: e.total_marks ?? 0,
                  status: e.status as "active" | "scheduled" | "ended",
                  difficulty: e.difficulty ?? "medium",
                  access_type: e.has_submitted ? "enrolled" : (e.is_paid === false ? "free" : "enrolled"),
                  has_submitted: e.has_submitted,
                  submission_percentage: e.submission_percentage,
                  is_paid: e.is_paid,
                }))}
                onStartTest={(examCode) => {
                  const found = assignedExams.find((e) => e.exam_code === examCode);
                  if (found?.has_submitted && found?.submission_id) {
                    setActivePortalTab("submissions");
                    loadSubDetail(found.submission_id);
                  } else {
                    window.location.href = isTeacher
                      ? `/exam/${examCode}?mode=teacher_preview`
                      : `/exam/${examCode}`;
                  }
                }}
              />
            </div>
          )}
        </div>
      )}

    </div>
  );
}
