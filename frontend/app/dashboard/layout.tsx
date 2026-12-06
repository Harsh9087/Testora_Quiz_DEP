"use client";

import { useAuthStore } from "../../store/authStore";
import { useRouter, usePathname } from "next/navigation";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { apiFetch, API_BASE, getApiBase } from "../../lib/api";
import { 
  GraduationCap, 
  BookOpen, 
  School, 
  Menu, 
  Home,
  FilePlus,
  Database,
  Monitor,
  Clock,
  X, 
  LogOut, 
  Settings, 
  Bell, 
  ExternalLink,
  UserCheck,
  Building2,
  Search,
  HelpCircle,
  Sun,
  Moon,
  Layers,
  FileText,
  User,
  Users,
  BarChart2,
  Sliders,
  ChevronDown,
  PanelLeftClose,
  PanelLeftOpen,
  ChevronsLeft,
  ChevronsRight,
  ArrowLeft,
  ChevronLeft,
  Sparkles,
  ShieldAlert,
  ChevronRight,
  Coins,
  Award,
  ClipboardList,
  Wand2,
  Crown,
  Code2,
  Cloud,
  FolderOpen,
  LayoutDashboard,
  Globe,
  Calculator,
  Brain,
  Terminal,
  Cpu,
  Briefcase,
  MessageSquare,
  Megaphone
} from "lucide-react";
import CreditRechargeModal from "./teacher/_components/CreditRechargeModal";
import NotificationHistoryModal from "./_components/NotificationHistoryModal";
import ThemeToggle from "../../components/ThemeToggle";
import AppLogo from "../../components/AppLogo";
import AIAgentGuideWidget from "../../components/AIAgentGuideWidget";
import OnboardingHost from "../../components/onboarding/OnboardingHost";
import TourLauncherButton from "../../components/onboarding/TourLauncherButton";
import { fetchStudentDirectories } from "../../lib/api/studentDirectories";
import { parseUtcDate } from "../../lib/dateUtils";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const { token, fullName, role, logout, avatarUrl, setAvatarUrl } = useAuthStore();
  const router = useRouter();
  const pathname = usePathname();
  const [mounted, setMounted] = useState(false);
  const [avatarError, setAvatarError] = useState(false);

  const getDisplayAvatarUrl = (url?: string | null) => {
    if (!url || typeof url !== "string" || url.trim() === "" || url.toLowerCase() === "none") return null;
    if (url.startsWith("http://") || url.startsWith("https://") || url.startsWith("data:")) {
      return url;
    }
    const baseUrl = getApiBase();
    return `${baseUrl}${url.startsWith("/") ? "" : "/"}${url}`;
  };
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [themeMode, setThemeMode] = useState<"light" | "dark">("light");
  const [settingsModalOpen, setSettingsModalOpen] = useState(false);
  const [creditRechargeModalOpen, setCreditRechargeModalOpen] = useState(false);
  const [rechargePackageId, setRechargePackageId] = useState<string | null>(null);
  const [userCredits, setUserCredits] = useState<number | null>(null);
  const [currentTab, setCurrentTab] = useState<string>("overview");
  
  // Notification Center State
  const [notifications, setNotifications] = useState<any[]>([]);
  const [unreadCount, setUnreadCount] = useState<number>(0);
  const [notifOpen, setNotifOpen] = useState<boolean>(false);
  const [notifHistoryModalOpen, setNotifHistoryModalOpen] = useState<boolean>(false);
  const notifRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    if (!notifOpen) return;
    const handleOutside = (e: Event) => {
      if (notifRef.current && !notifRef.current.contains(e.target as Node)) {
        setNotifOpen(false);
      }
    };
    const handleEsc = (e: KeyboardEvent) => {
      if (e.key === "Escape") setNotifOpen(false);
    };
    document.addEventListener("pointerdown", handleOutside, true);
    document.addEventListener("touchstart", handleOutside, true);
    document.addEventListener("keydown", handleEsc);
    return () => {
      document.removeEventListener("pointerdown", handleOutside, true);
      document.removeEventListener("touchstart", handleOutside, true);
      document.removeEventListener("keydown", handleEsc);
    };
  }, [notifOpen]);

  // Real Database Counts for Sidebar Badges (No fake numbers)
  const [sidebarStats, setSidebarStats] = useState<{
    assessments: number | null;
    questionBank: number | null;
    knowledgeBase: number | null;
    studentDirectory: number | null;
    registrationForms: number | null;
    liveProctoring: number | null;
    classroomUnread: number | null;
    classroomsCount: number | null;
  }>({
    assessments: null,
    questionBank: null,
    knowledgeBase: null,
    studentDirectory: null,
    registrationForms: null,
    liveProctoring: null,
    classroomUnread: null,
    classroomsCount: null,
  });

  const [currentStudyCategory, setCurrentStudyCategory] = useState<string>("all");
  const [studyCategoriesOpen, setStudyCategoriesOpen] = useState<boolean>(false);
  const [studyCategories, setStudyCategories] = useState<any[]>([
    {
      slug: "company_notes",
      name: "Company Notes (TCS, Wipro & More)",
      icon: "Building2",
      badge: null,
      badge_color: null,
      count: 2,
    },
    {
      slug: "dsa",
      name: "DSA & Problem Solving",
      icon: "Code2",
      badge: null,
      badge_color: null,
      count: 2,
    },
    {
      slug: "web_development",
      name: "Web Development",
      icon: "Monitor",
      badge: null,
      badge_color: null,
      count: 1,
    },
    {
      slug: "cloud_computing",
      name: "Cloud Computing",
      icon: "Cloud",
      badge: null,
      badge_color: null,
      count: 1,
    },
    {
      slug: "all",
      name: "All Study Materials",
      icon: "FolderOpen",
      badge: "FREE",
      badge_color: "green",
      count: 6,
    },
  ]);

  const fetchStudyCategories = async () => {
    try {
      const res = await apiFetch("/study-materials/categories");
      if (res.ok) {
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) {
          setStudyCategories(data);
        }
      }
    } catch {}
  };

  useEffect(() => {
    fetchStudyCategories();
  }, []);

  useEffect(() => {
    if (typeof window !== "undefined") {
      const params = new URLSearchParams(window.location.search);
      const cat = params.get("category");
      if (cat) {
        setCurrentStudyCategory(cat);
      } else if (pathname === "/dashboard/study-material") {
        setCurrentStudyCategory("all");
      }
    }
  }, [pathname]);

  const renderCategoryIcon = (iconName?: string, slug?: string) => {
    if (slug === "company_notes" || iconName === "Building2") {
      return <Building2 className="h-4 w-4" />;
    }
    if (slug === "quantitative_aptitude" || iconName === "Calculator") {
      return <Calculator className="h-4 w-4" />;
    }
    if (slug === "logical_reasoning" || iconName === "Brain") {
      return <Brain className="h-4 w-4" />;
    }
    if (slug === "verbal_ability") {
      return <BookOpen className="h-4 w-4" />;
    }
    if (slug === "programming_fundamentals" || iconName === "Terminal") {
      return <Terminal className="h-4 w-4" />;
    }
    if (slug === "technical_subjects" || iconName === "Cpu") {
      return <Cpu className="h-4 w-4" />;
    }
    if (slug === "placement_preparation" || iconName === "Briefcase") {
      return <Briefcase className="h-4 w-4" />;
    }
    if (slug === "dsa" || iconName === "Code2") {
      return <Code2 className="h-4 w-4" />;
    }
    if (slug === "web_development" || iconName === "Monitor") {
      return <Monitor className="h-4 w-4" />;
    }
    if (slug === "cloud_computing" || iconName === "Cloud") {
      return <Cloud className="h-4 w-4" />;
    }
    if (slug === "all" || iconName === "FolderOpen") {
      return <FolderOpen className="h-4 w-4" />;
    }
    return <BookOpen className="h-4 w-4" />;
  };

  const fetchSidebarStats = async () => {
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) return;
    try {
      const [examsRes, docsRes, practiceCountRes, dirsRes, formsRes, clsRes] = await Promise.all([
        apiFetch("/exams/", { token: activeToken }).catch(() => null),
        apiFetch("/kb/documents", { token: activeToken }).catch(() => null),
        apiFetch("/kb/questions/practice?limit=1", { token: activeToken }).catch(() => null),
        fetchStudentDirectories(activeToken).catch(() => []),
        apiFetch("/registration-forms", { token: activeToken }).catch(() => null),
        apiFetch("/classrooms/", { token: activeToken }).catch(() => null),
      ]);

      let examsCount = 0;
      let liveCount = 0;
      if (examsRes && examsRes.ok) {
        const examsData = await examsRes.json().catch(() => []);
        if (Array.isArray(examsData)) {
          examsCount = examsData.length;
          const now = new Date();
          liveCount = examsData.filter((e: any) => {
            if (!e.is_published) return false;
            const start = e.start_time ? parseUtcDate(e.start_time) : null;
            const end = e.end_time ? parseUtcDate(e.end_time) : null;
            if (start && now < start) return false;
            if (end && now > end) return false;
            return true;
          }).length;
        }
      }

      let docsCount = 0;
      if (docsRes && docsRes.ok) {
        const docsData = await docsRes.json().catch(() => []);
        if (Array.isArray(docsData)) docsCount = docsData.length;
      }

      let bankCount = 0;
      if (practiceCountRes && practiceCountRes.ok) {
        const pd = await practiceCountRes.json().catch(() => ({}));
        if (typeof pd?.total === "number") bankCount = pd.total;
      }

      let classroomUnread = 0;
      let classroomsCount = 0;
      if (clsRes && clsRes.ok) {
        const cd = await clsRes.json().catch(() => ({}));
        if (typeof cd?.total_unread === "number") classroomUnread = cd.total_unread;
        if (typeof cd?.total === "number") classroomsCount = cd.total;
      }

      let studentsCount = 0;
      if (Array.isArray(dirsRes)) {
        studentsCount = dirsRes.reduce((acc: number, d: any) => acc + (d.student_count || 0), 0);
        if (studentsCount === 0 && dirsRes.length > 0) {
          studentsCount = dirsRes.length;
        }
      }

      let formsCount = 0;
      if (formsRes && formsRes.ok) {
        const formsData = await formsRes.json().catch(() => []);
        if (Array.isArray(formsData)) formsCount = formsData.length;
      }

      setSidebarStats({
        assessments: examsCount,
        knowledgeBase: docsCount,
        questionBank: bankCount,
        studentDirectory: studentsCount,
        registrationForms: formsCount,
        liveProctoring: liveCount,
        classroomUnread,
        classroomsCount,
      });
    } catch (err) {
      console.warn("Sidebar stats fetch notice:", err);
    }
  };

  const fetchUserCredits = async () => {
    if (!token) return;
    try {
      const res = await apiFetch("/payments/credits/balance", { token });
      if (res.ok) {
        const data = await res.json();
        setUserCredits(data.credits_balance ?? 0);
      }
    } catch {}
  };

  const fetchNotifications = async () => {
    if (!token) return;
    try {
      const res = await apiFetch("/notifications/?limit=10", { token });
      if (res.ok) {
        const data = await res.json();
        setNotifications(Array.isArray(data) ? data : []);
      }
      const countRes = await apiFetch("/notifications/unread-count", { token });
      if (countRes.ok) {
        const cData = await countRes.json();
        setUnreadCount(cData.count || 0);
      }
    } catch {}
  };

  const markRead = async (id: string) => {
    try {
      await apiFetch(`/notifications/${id}/read`, { token, method: "POST" });
      fetchNotifications();
    } catch {}
  };

  const markAllRead = async () => {
    try {
      await apiFetch("/notifications/read-all", { token, method: "POST" });
      fetchNotifications();
    } catch {}
  };

  useEffect(() => {
    if (typeof window !== "undefined") {
      useAuthStore.getState().syncFromStorage();
      const savedCollapsed = localStorage.getItem("sidebar_collapsed");
      if (savedCollapsed !== null) {
        setSidebarCollapsed(savedCollapsed === "true");
      }
    }
    setMounted(true);
    const saved = (localStorage.getItem("theme_mode") || localStorage.getItem("theme")) as "light" | "dark" | null;
    const mode = saved === "dark" ? "dark" : "light";
    setThemeMode(mode);
    applyTheme(mode);
    
    fetchNotifications();
    fetchUserCredits();
    if (role === "teacher" || role === "super_admin" || role === "admin" || role === "inst_admin") {
      fetchSidebarStats();
    }

    // Fetch and sync user profile to ensure avatar and name are fresh
    if (token) {
      apiFetch("/auth/me", { token })
        .then(async (res) => {
          if (res.ok) {
            const data = await res.json();
            if (data) {
              if (data.avatar_url) {
                setAvatarUrl(data.avatar_url);
                setAvatarError(false);
              }
              if (data.full_name) {
                useAuthStore.getState().updateFullName(data.full_name);
              }
            }
          }
        })
        .catch(() => {});
    }

    const handleRefreshStats = () => {
      fetchSidebarStats();
      fetchUserCredits();
    };
    window.addEventListener("refresh-sidebar-stats", handleRefreshStats);
    window.addEventListener("credits-updated", fetchUserCredits);

    const handleAvatarUpdated = (e: any) => {
      const newUrl = e?.detail ?? (typeof window !== "undefined" ? localStorage.getItem("avatarUrl") : null);
      setAvatarUrl(newUrl);
      setAvatarError(false);
    };
    window.addEventListener("avatar-updated", handleAvatarUpdated);

    const handleOpenRecharge = (e: Event) => {
      const custom = e as CustomEvent<{ packageId?: string }>;
      setRechargePackageId(custom.detail?.packageId ?? null);
      setCreditRechargeModalOpen(true);
    };
    window.addEventListener("open-credit-recharge", handleOpenRecharge);

    const handleOpenSidebarMenu = () => {
      setSidebarOpen(true);
    };
    const handleCloseSidebarMenu = () => {
      setSidebarOpen(false);
    };
    window.addEventListener("open-sidebar-menu", handleOpenSidebarMenu);
    window.addEventListener("close-sidebar-menu", handleCloseSidebarMenu);

    const handleVisibilityChange = () => {
      if (typeof document !== "undefined" && document.visibilityState === "visible") {
        fetchNotifications();
        fetchUserCredits();
      }
    };
    if (typeof document !== "undefined") {
      document.addEventListener("visibilitychange", handleVisibilityChange);
    }

    // High performance background polling (45s, tab visible only, avoids CPU/network freezing on mobile)
    const interval = setInterval(() => {
      if (typeof document !== "undefined" && document.visibilityState !== "visible") return;
      fetchNotifications();
      fetchUserCredits();
    }, 45000);

    return () => {
      clearInterval(interval);
      if (typeof document !== "undefined") {
        document.removeEventListener("visibilitychange", handleVisibilityChange);
      }
      window.removeEventListener("refresh-sidebar-stats", handleRefreshStats);
      window.removeEventListener("credits-updated", fetchUserCredits);
      window.removeEventListener("avatar-updated", handleAvatarUpdated);
      window.removeEventListener("open-credit-recharge", handleOpenRecharge);
      window.removeEventListener("open-sidebar-menu", handleOpenSidebarMenu);
      window.removeEventListener("close-sidebar-menu", handleCloseSidebarMenu);
    };
  }, [token]);

  const applyTheme = (mode: "light" | "dark") => {
    if (mode === "dark") {
      document.documentElement.classList.add("dark");
      document.documentElement.setAttribute("data-theme", "dark");
      localStorage.setItem("theme", "dark");
      localStorage.setItem("theme_mode", "dark");
    } else {
      document.documentElement.classList.remove("dark");
      document.documentElement.setAttribute("data-theme", "light");
      localStorage.setItem("theme", "light");
      localStorage.setItem("theme_mode", "light");
    }
  };

  const toggleTheme = () => {
    const nextMode = themeMode === "light" ? "dark" : "light";
    setThemeMode(nextMode);
    applyTheme(nextMode);
  };

  const toggleSidebarCollapsed = () => {
    const nextState = !sidebarCollapsed;
    setSidebarCollapsed(nextState);
    if (typeof window !== "undefined") {
      localStorage.setItem("sidebar_collapsed", String(nextState));
    }
  };



  useEffect(() => {
    if (mounted) {
      const getStoredCookie = (name: string) => {
        if (typeof document === "undefined") return null;
        const match = document.cookie.match(new RegExp("(^|;\\s*)(" + name + ")=([^;]*)"));
        return match ? decodeURIComponent(match[3]) : null;
      };
      const activeToken = token || (typeof window !== "undefined" ? (localStorage.getItem("token") || getStoredCookie("token")) : null);
      if (!activeToken) {
        router.replace("/login");
      }
    }
  }, [mounted, token, router]);

  useEffect(() => {
    if (!mounted) return;
    const effectiveRole = role || (typeof window !== "undefined" ? (localStorage.getItem("role") || localStorage.getItem("selected_login_role")) : null);
    if (!effectiveRole) return;

    if (effectiveRole === "student" && pathname?.startsWith("/dashboard/teacher")) {
      router.replace("/dashboard/student");
    } else if ((effectiveRole === "teacher" || effectiveRole === "inst_admin" || effectiveRole === "super_admin") && pathname === "/dashboard/student") {
      router.replace(effectiveRole === "teacher" ? "/dashboard/teacher" : "/admin");
    }
  }, [mounted, role, pathname, router]);

  useEffect(() => {
    const handlePop = () => {
      const params = new URLSearchParams(window.location.search);
      const tab = params.get("tab");
      const hash = window.location.hash.replace("#", "");
      if (tab) {
        setCurrentTab(tab);
      } else if (hash) {
        setCurrentTab(hash);
      } else if (pathname === "/dashboard/teacher" || pathname === "/dashboard/student") {
        setCurrentTab("overview");
      }
    };
    handlePop();
    const handleSwitch = (e: any) => {
      if (e.detail) {
        setCurrentTab(e.detail === "all" || e.detail === "assigned" ? "overview" : e.detail);
      }
    };
    window.addEventListener("hashchange", handlePop);
    window.addEventListener("popstate", handlePop);
    window.addEventListener("switch-tab", handleSwitch);
    return () => {
      window.removeEventListener("hashchange", handlePop);
      window.removeEventListener("popstate", handlePop);
      window.removeEventListener("switch-tab", handleSwitch);
    };
  }, [pathname]);

  const navToTab = (tab: string) => {
    closeSidebarMobile();
    const isStudent = role === "student" || pathname?.startsWith("/dashboard/student");
    const normalized = (tab === "all" || tab === "overview" || tab === "assigned" || !tab) ? "overview" : tab;
    setCurrentTab(normalized);

    if (isStudent) {
      const studentTab = normalized === "overview" ? "assigned" : normalized;
      const targetUrl = normalized === "overview" ? "/dashboard/student" : `/dashboard/student?tab=${studentTab}`;
      const cleanPath = (pathname || "").replace(/\/$/, "");
      if (cleanPath === "/dashboard/student") {
        window.history.pushState(null, "", targetUrl);
        window.scrollTo(0, 0);
        window.dispatchEvent(new CustomEvent("switch-tab", { detail: studentTab }));
      } else {
        router.push(targetUrl);
      }
      return;
    }

    const cleanPath = (pathname || "").replace(/\/$/, "");
    const targetUrl = normalized === "overview" ? "/dashboard/teacher" : `/dashboard/teacher?tab=${normalized}`;
    if (cleanPath === "/dashboard/teacher") {
      window.history.pushState(null, "", targetUrl);
      window.scrollTo(0, 0);
      window.dispatchEvent(new CustomEvent("switch-tab", { detail: normalized }));
    } else {
      router.push(targetUrl);
    }
  };

  const isTabActive = (tab: string) => {
    if (!pathname?.startsWith("/dashboard/teacher")) return false;
    if (tab === "overview" || tab === "all") {
      return currentTab === "overview" || currentTab === "all" || !currentTab;
    }
    if (tab === "placement-tests" || tab === "company-tests") {
      return currentTab === "placement-tests" || currentTab === "company-tests";
    }
    return currentTab === tab;
  };

  const isTeacher = pathname?.startsWith("/dashboard/teacher") || (mounted && (role === "teacher" || role === "inst_admin" || role === "super_admin"));
  const profileUrl = (role === "student" || (!isTeacher && role !== "teacher"))
    ? "/dashboard/student/profile"
    : "/dashboard/teacher/profile";

  const closeSidebarMobile = () => {
    setSidebarOpen(false);
  };

  // Lock body/window scroll while inside dashboard so internal layout scrolls smoothly
  useEffect(() => {
    if (typeof window === "undefined") return;

    window.scrollTo(0, 0);
    document.documentElement.scrollTop = 0;
    document.body.scrollTop = 0;

    const prevHtmlOverflow = document.documentElement.style.overflow;
    const prevHtmlHeight = document.documentElement.style.height;
    const prevBodyOverflow = document.body.style.overflow;
    const prevBodyHeight = document.body.style.height;

    document.documentElement.style.overflow = "hidden";
    document.documentElement.style.height = "100%";
    document.body.style.overflow = "hidden";
    document.body.style.height = "100%";

    return () => {
      document.documentElement.style.overflow = prevHtmlOverflow;
      document.documentElement.style.height = prevHtmlHeight;
      document.body.style.overflow = prevBodyOverflow;
      document.body.style.height = prevBodyHeight;
    };
  }, [pathname]);

  // Lock body scroll when mobile drawer is open
  useEffect(() => {
    if (typeof window === "undefined") return;

    if (sidebarOpen && window.innerWidth < 768) {
      document.body.style.overflow = "hidden";
    }

    return () => {
      if (!sidebarOpen) {
        document.body.style.overflow = "hidden";
      }
    };
  }, [sidebarOpen]);

  // Subview title listener for nested modules (e.g. "Edit Assessment", "Candidate Results")
  const [subviewTitle, setSubviewTitle] = useState<string | null>(null);

  useEffect(() => {
    const handleSubview = (e: any) => {
      setSubviewTitle(e.detail || null);
    };
    window.addEventListener("breadcrumb-subview", handleSubview);
    return () => window.removeEventListener("breadcrumb-subview", handleSubview);
  }, []);

  useEffect(() => {
    setSubviewTitle(null);
  }, [pathname, currentTab]);

  interface BreadcrumbItem {
    label: string;
    href?: string;
    onClick?: () => void;
    isCurrent?: boolean;
  }

  const getBreadcrumbs = (): BreadcrumbItem[] => {
    const items: BreadcrumbItem[] = [
      { label: "Testora Quiz", href: "/" }
    ];

    if (pathname === "/dashboard/study-material") {
      items.push({ label: "Study Material", href: "/dashboard/study-material" });
      items.push({ label: "Placement Notes & Resources", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/settings") {
      items.push({ label: "Settings & Account", href: "/dashboard/settings" });
      items.push({ label: "Settings", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/teacher/profile") {
      items.push({ label: "Settings & Account", href: "/dashboard/settings" });
      items.push({ label: "Profile & Billing", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/student/profile") {
      items.push({ label: "Settings & Account", href: "/dashboard/settings" });
      items.push({ label: "Student Profile & Account", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/profile") {
      items.push({ label: "Settings & Account", href: "/dashboard/settings" });
      items.push({ label: "User Profile", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/support") {
      items.push({ label: "Settings & Account", href: "/dashboard/settings" });
      items.push({ label: "Help & Support", isCurrent: true });
      return items;
    }

    if (pathname === "/dashboard/student") {
      items.push({ label: "Dashboard", href: "/dashboard/student" });
      items.push({ label: "Assessments", isCurrent: true });
      return items;
    }

    // Teacher Workspace / Creator Studio
    if (pathname?.startsWith("/dashboard/teacher")) {
      if (currentTab === "reports") {
        items.push({
          label: "Analytics & Reports",
          onClick: () => navToTab("reports"),
        });
        if (subviewTitle) {
          items.push({
            label: "Results & Gradebook",
            onClick: () => setSubviewTitle(null),
          });
          items.push({
            label: subviewTitle,
            isCurrent: true,
          });
        } else {
          items.push({
            label: "Results & Gradebook",
            isCurrent: true,
          });
        }
        return items;
      }

      if (currentTab === "proctoring") {
        items.push({
          label: "Live & Monitoring",
          onClick: () => navToTab("proctoring"),
        });
        items.push({
          label: "Live Proctoring",
          isCurrent: true,
        });
        return items;
      }

      if (currentTab === "logs") {
        items.push({
          label: "Live & Monitoring",
          onClick: () => navToTab("logs"),
        });
        items.push({
          label: "Activity Logs",
          isCurrent: true,
        });
        return items;
      }

      if (currentTab === "credits") {
        items.push({
          label: "Settings & Account",
          href: "/dashboard/settings",
        });
        items.push({
          label: "Recharge Credits",
          isCurrent: true,
        });
        return items;
      }

      // Main Dashboard
      const isOverview = !currentTab || currentTab === "overview" || currentTab === "all";
      items.push({
        label: "Main Dashboard",
        onClick: () => navToTab("overview"),
      });

      let leafLabel = "Main Dashboard";
      if (currentTab === "exams") leafLabel = "Assessments";
      else if (currentTab === "create") leafLabel = "Create Quiz";
      else if (currentTab === "bank") leafLabel = "Question Bank";
      else if (currentTab === "kb") leafLabel = "Knowledge Base";
      else if (currentTab === "students") leafLabel = "Student Directory";
      else if (currentTab === "forms") leafLabel = "Forms & Registrations";
      else if (currentTab === "custom-forms") leafLabel = "AI Form Builder";
      else if (currentTab === "mock-tests") leafLabel = "Mock Test Library";
      else if (currentTab === "placement-tests" || currentTab === "company-tests") leafLabel = "Placement Mock Test";
      else if (currentTab === "certificates") leafLabel = "Certificates & Awards";

      if (subviewTitle && !isOverview) {
        items.push({
          label: leafLabel,
          onClick: () => setSubviewTitle(null),
        });
        items.push({
          label: subviewTitle,
          isCurrent: true,
        });
      } else {
        items.push({
          label: leafLabel,
          isCurrent: true,
        });
      }
      return items;
    }

    // Fallback for any other dashboard path
    const cleanPath = pathname?.replace(/^\/dashboard\/?/, "") || "";
    const segments = cleanPath.split("/").filter(Boolean);
    if (segments.length === 0) {
      items.push({ label: "Dashboard", isCurrent: true });
    } else {
      segments.forEach((seg, i) => {
        const isLast = i === segments.length - 1;
        const formatted = seg.charAt(0).toUpperCase() + seg.slice(1).replace(/-/g, " ");
        items.push({
          label: formatted,
          href: isLast ? undefined : `/dashboard/${segments.slice(0, i + 1).join("/")}`,
          isCurrent: isLast,
        });
      });
    }

    return items;
  };

  const breadcrumbItems = getBreadcrumbs();
  const leafItem = breadcrumbItems[breadcrumbItems.length - 1];
  const parentItem = breadcrumbItems.length >= 2 ? breadcrumbItems[breadcrumbItems.length - 2] : null;

  return (
    <div className="fixed inset-0 flex h-full w-full bg-[#F8FAFC] dark:bg-[#0B1120] overflow-hidden text-[#111827] dark:text-[#F1F5F9]">
      
      {/* Mobile Backdrop Overlay */}
      {sidebarOpen && (
        <div 
          className="fixed inset-0 bg-black/50 backdrop-blur-xs z-40 md:hidden"
          onClick={closeSidebarMobile}
        />
      )}

      {/* ══════════════════════════════════════════════════════
          SIDEBAR NAVIGATION (Expanded: 260px | Collapsed: 72px)
         ══════════════════════════════════════════════════════ */}
      <aside 
        className={`fixed md:static inset-y-0 left-0 z-50 bg-white dark:bg-[#0F172A] border-r border-slate-200 dark:border-[#263449] flex flex-col shrink-0 transition-all duration-300 ease-in-out shadow-lg md:shadow-none w-[300px] xs:w-[315px] sm:w-72 max-w-[85vw] ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full md:translate-x-0"
        } ${sidebarCollapsed ? "md:!w-[72px]" : "md:w-64"}`}
      >
        {/* Brand Header */}
        <div className="h-16 px-4 border-b border-slate-200 dark:border-[#263449] flex items-center justify-between shrink-0 bg-white dark:bg-[#0F172A]">
          <div className={`flex items-center gap-2 overflow-hidden ${sidebarCollapsed ? "md:justify-center md:w-full" : ""}`}>
            {sidebarCollapsed ? (
              <a href="/" title="Testora Quiz" className="p-1 rounded-xl hover:opacity-90 transition-opacity flex items-center justify-center">
                <AppLogo variant="stacked" height={36} />
              </a>
            ) : (
              <div className="flex items-center gap-2 overflow-hidden py-1">
                <a href="/" title="Testora Quiz" className="hover:opacity-95 transition-opacity shrink-0">
                  <AppLogo variant="row" height={38} />
                </a>
              </div>
            )}
          </div>
          
          <button 
            onClick={toggleSidebarCollapsed}
            className={`hidden md:flex p-1.5 rounded-xl border border-slate-200/80 dark:border-slate-800 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer ${sidebarCollapsed ? "md:hidden" : ""}`}
            title="Collapse Sidebar"
          >
            <ChevronsLeft className="h-4 w-4" />
          </button>

          {/* Mobile Close Button */}
          <button 
            onClick={closeSidebarMobile}
            className="md:hidden p-1.5 rounded-xl text-slate-500 hover:text-slate-900 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
            aria-label="Close Sidebar"
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        {/* Collapsed Mode Expand Button */}
        {sidebarCollapsed && (
          <div className="hidden md:flex justify-center pt-2.5 pb-2 border-b border-slate-200 dark:border-[#263449]">
            <button
              onClick={toggleSidebarCollapsed}
              className="p-1.5 rounded-xl border border-slate-200/80 dark:border-slate-800 text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer"
              title="Expand Sidebar"
            >
              <ChevronsRight className="h-4 w-4" />
            </button>
          </div>
        )}
        
        {/* Navigation Links */}
        <nav className="flex-1 px-3 py-3 space-y-4 overflow-y-auto overflow-x-hidden">
          {/* Sleek Compact Premium Upgrade Banner */}
          {!sidebarCollapsed ? (
            <div 
              onClick={() => {
                closeSidebarMobile();
                setCreditRechargeModalOpen(true);
              }}
              className="group relative cursor-pointer overflow-hidden rounded-xl p-2 bg-gradient-to-r from-[#2A1B4E] via-[#1E1B4B] to-[#172554] text-white shadow-2xs hover:shadow-indigo-500/20 transition-all duration-200 border border-purple-400/30 hover:border-purple-400/60"
            >
              <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_var(--tw-gradient-stops))] from-amber-400/15 via-transparent to-transparent pointer-events-none" />
              
              <div className="relative flex items-center justify-between gap-1.5">
                <div className="flex items-center gap-1.5 min-w-0">
                  <div className="w-6 h-6 rounded-lg bg-amber-400/20 text-amber-300 border border-amber-400/30 flex items-center justify-center shrink-0">
                    <Crown className="w-3 h-3 fill-amber-400 text-amber-400" />
                  </div>
                  <div className="min-w-0">
                    <div className="flex items-center gap-1">
                      <span className="text-[10.5px] font-bold text-white tracking-tight truncate">
                        Testora Premium
                      </span>
                      <span className="px-1 py-0.2 rounded text-[7.5px] font-black uppercase bg-amber-400 text-slate-950 tracking-wider shrink-0">
                        PRO
                      </span>
                    </div>
                    <p className="text-[8.5px] text-purple-200/90 truncate font-medium leading-tight">
                      Unlock tests, AI &amp; creator tools
                    </p>
                  </div>
                </div>

                <div className="shrink-0 flex items-center">
                  <span className="px-1.5 py-0.5 rounded text-[8.5px] font-bold bg-amber-400 hover:bg-amber-300 text-slate-950 transition-colors whitespace-nowrap shadow-2xs flex items-center gap-0.5 group-hover:scale-105">
                    Plans →
                  </span>
                </div>
              </div>
            </div>
          ) : (
            <div className="hidden md:flex justify-center">
              <button
                type="button"
                onClick={() => setCreditRechargeModalOpen(true)}
                className="group relative p-2 rounded-xl bg-gradient-to-br from-indigo-900 to-purple-900 text-amber-400 border border-purple-400/30 shadow-md hover:scale-105 transition-transform cursor-pointer"
                title="Testora Premium Plans"
              >
                <Crown className="w-4 h-4 fill-amber-400 text-amber-400" />
                <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                  Testora Premium Plans
                </span>
              </button>
            </div>
          )}

          {/* Main Dashboard (Standalone, Open at Top without any section label) */}
          {isTeacher && (
            <div className="space-y-1">
              <button 
                onClick={() => navToTab("overview")}
                className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                  sidebarCollapsed ? "md:justify-center md:px-0" : ""
                } ${
                  isTabActive("overview")
                    ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                    : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                }`}
              >
                <div className="w-8 h-8 rounded-xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                  <Home className="h-4 w-4" />
                </div>
                <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                  Main Dashboard
                </span>
                {!sidebarCollapsed && (
                  <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                )}
                {sidebarCollapsed && (
                  <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                    Main Dashboard
                  </span>
                )}
              </button>
            </div>
          )}

          {/* SECTION: ASSESSMENT MANAGEMENT (OR STUDENT NAVIGATION) */}
          <div className="space-y-1">
            <div className={`text-[10px] font-bold text-slate-400 dark:text-slate-500 px-2 mb-1.5 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
              {isTeacher ? "Assessment Management" : "Dashboard Navigation"}
            </div>
            {sidebarCollapsed && (
              <div className="hidden md:block w-6 h-0.5 bg-slate-200 dark:bg-slate-800 mx-auto mb-2 rounded" />
            )}

            <div className="space-y-1">
              {isTeacher ? (
                <>
                  {/* Assessments */}
                  <button 
                    onClick={() => navToTab("exams")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("exams")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <GraduationCap className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Assessments
                    </span>
                    {!sidebarCollapsed && sidebarStats.assessments !== null && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-blue-50 text-blue-600 dark:bg-blue-950/80 dark:text-blue-300 shrink-0">
                        {sidebarStats.assessments}
                      </span>
                    )}
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Assessments {sidebarStats.assessments !== null ? `(${sidebarStats.assessments})` : ""}
                      </span>
                    )}
                  </button>

                  {/* Create Quiz */}
                  <button 
                    onClick={() => navToTab("create")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("create")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <FilePlus className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Create Quiz
                    </span>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Create Quiz Wizard
                      </span>
                    )}
                  </button>

                  {/* Question Bank */}
                  <button 
                    onClick={() => navToTab("bank")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("bank")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <Database className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Question Bank
                    </span>
                    {!sidebarCollapsed && sidebarStats.questionBank !== null && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-amber-50 text-amber-600 dark:bg-amber-950/80 dark:text-amber-300 shrink-0">
                        {sidebarStats.questionBank}
                      </span>
                    )}
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Question Bank {sidebarStats.questionBank !== null ? `(${sidebarStats.questionBank})` : ""}
                      </span>
                    )}
                  </button>

                  {/* Knowledge Base */}
                  <button 
                    onClick={() => navToTab("kb")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("kb")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <BookOpen className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Knowledge Base
                    </span>
                    {!sidebarCollapsed && sidebarStats.knowledgeBase !== null && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-purple-50 text-purple-600 dark:bg-purple-950/80 dark:text-purple-300 shrink-0">
                        {sidebarStats.knowledgeBase}
                      </span>
                    )}
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Knowledge Base {sidebarStats.knowledgeBase !== null ? `(${sidebarStats.knowledgeBase})` : ""}
                      </span>
                    )}
                  </button>

                  {/* Student Directory */}
                  <button 
                    onClick={() => navToTab("students")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("students")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-teal-50 dark:bg-teal-950/60 text-teal-600 dark:text-teal-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <Users className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Student Directory
                    </span>
                    {!sidebarCollapsed && sidebarStats.studentDirectory !== null && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-emerald-50 text-emerald-600 dark:bg-emerald-950/80 dark:text-emerald-300 shrink-0">
                        {sidebarStats.studentDirectory}
                      </span>
                    )}
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Student Directory {sidebarStats.studentDirectory !== null ? `(${sidebarStats.studentDirectory})` : ""}
                      </span>
                    )}
                  </button>

                  {/* Forms & Registrations */}
                  <button 
                    onClick={() => navToTab("forms")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("forms")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-rose-50 dark:bg-rose-950/60 text-rose-600 dark:text-rose-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <ClipboardList className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      Forms & Registrations
                    </span>
                    {!sidebarCollapsed && sidebarStats.registrationForms !== null && (
                      <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-rose-50 text-rose-600 dark:bg-rose-950/80 dark:text-rose-300 shrink-0">
                        {sidebarStats.registrationForms}
                      </span>
                    )}
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Forms & Registrations {sidebarStats.registrationForms !== null ? `(${sidebarStats.registrationForms})` : ""}
                      </span>
                    )}
                  </button>

                  {/* AI Form Builder */}
                  <button 
                    onClick={() => navToTab("custom-forms")}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      isTabActive("custom-forms")
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-sky-50 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                      <Wand2 className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      AI Form Builder
                    </span>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        AI Form Builder
                      </span>
                    )}
                  </button>
                  {/* COMMUNITY & CLASSROOM (Teacher) */}
                  <div className={`pt-2 pb-1 px-2 text-[10px] font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Community &amp; Classroom
                  </div>
                  <Link
                    href="/dashboard/classrooms"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/classrooms"
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center shrink-0">
                      <Users className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      My Classrooms
                    </span>
                    {!sidebarCollapsed && sidebarStats.classroomUnread !== null && sidebarStats.classroomUnread > 0 && (
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-600 text-white shrink-0">
                        {sidebarStats.classroomUnread}
                      </span>
                    )}
                    {!sidebarCollapsed && <ChevronRight className="h-3.5 w-3.5 text-slate-300 shrink-0" />}
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=chats"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-sky-50 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400 flex items-center justify-center shrink-0">
                      <MessageSquare className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Group Chats</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=announcements"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0">
                      <Megaphone className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Announcements</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=assignments"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center shrink-0">
                      <ClipboardList className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Assignments</span>
                  </Link>
                </>
              ) : (
                <div className="space-y-1">
                  {/* Dashboard (Student) */}
                  <a
                    href="/dashboard/student"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.history.pushState(null, "", "/dashboard/student");
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "assigned" }));
                        setCurrentTab("overview");
                        window.scrollTo(0, 0);
                      } else {
                        router.push("/dashboard/student");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && (currentTab === "overview" || currentTab === "assigned" || !currentTab || (currentTab !== "company-tests" && currentTab !== "mock-tests" && currentTab !== "certificates" && currentTab !== "study-materials" && currentTab !== "submissions" && currentTab !== "progress"))
                        ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab !== "company-tests" && currentTab !== "mock-tests" && currentTab !== "certificates" && currentTab !== "question-bank" && currentTab !== "study-materials"
                        ? "bg-blue-600 text-white shadow-xs shadow-blue-500/25"
                        : "bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400"
                    }`}>
                      <LayoutDashboard className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                        Dashboard
                      </span>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        Active Tests &amp; Overview
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Dashboard
                      </span>
                    )}
                  </a>

                  {/* Mock Test Library (Student) */}
                  <a
                    href="/dashboard/student?tab=mock-tests"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "mock-tests" }));
                        window.history.pushState(null, "", "/dashboard/student?tab=mock-tests");
                        setCurrentTab("mock-tests");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && currentTab === "mock-tests"
                        ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab === "mock-tests"
                        ? "bg-blue-600 text-white shadow-xs shadow-blue-500/25"
                        : "bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400"
                    }`}>
                      <GraduationCap className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                          Mock Test Library
                        </span>
                        <span className="px-1.5 py-0.2 rounded text-[9px] font-extrabold bg-emerald-100 text-emerald-800 dark:bg-emerald-950/80 dark:text-emerald-300 shrink-0">
                          100% Free
                        </span>
                      </div>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        JEE, NEET, Engineering, PYQs
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Mock Test Library (100% Free)
                      </span>
                    )}
                  </a>

                  {/* My Verified Certificates (Student) */}
                  <a
                    href="/dashboard/student?tab=certificates"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "certificates" }));
                        window.history.pushState(null, "", "/dashboard/student?tab=certificates");
                        setCurrentTab("certificates");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && currentTab === "certificates"
                        ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab === "certificates"
                        ? "bg-amber-500 text-white shadow-xs shadow-amber-500/25"
                        : "bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400"
                    }`}>
                      <Award className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                          My Certificates
                        </span>
                        <span className="px-1.5 py-0.2 rounded text-[9px] font-extrabold bg-amber-100 text-amber-800 dark:bg-amber-950/80 dark:text-amber-300 shrink-0">
                          Verified
                        </span>
                      </div>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        Passing &amp; Merit Credentials
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        My Verified Certificates
                      </span>
                    )}
                  </a>

                  {/* Company Placement Tests Section (TCS, Infosys, HCL, etc.) */}
                  <a
                    href="/dashboard/student?tab=company-tests"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "company-tests" }));
                        window.history.pushState(null, "", "/dashboard/student?tab=company-tests");
                        setCurrentTab("company-tests");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && currentTab === "company-tests"
                        ? "bg-emerald-50/90 text-emerald-800 dark:bg-emerald-950/60 dark:text-emerald-300 border border-emerald-200/80 dark:border-emerald-800/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab === "company-tests"
                        ? "bg-emerald-600 text-white shadow-xs shadow-emerald-500/25"
                        : "bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400"
                    }`}>
                      <Building2 className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                          Placement Tests
                        </span>
                        <span className="px-1.5 py-0.2 rounded text-[9px] font-extrabold bg-blue-100 text-blue-800 dark:bg-blue-950/80 dark:text-blue-300 shrink-0">
                          Free
                        </span>
                      </div>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        TCS, Infosys, HCL, Wipro
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Placement Tests (TCS, Infosys, HCL)
                      </span>
                    )}
                  </a>

                  {/* Question Bank Practice (Student) */}
                  <a
                    href="/dashboard/student?tab=question-bank"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "question-bank" }));
                        window.history.pushState(null, "", "/dashboard/student?tab=question-bank");
                        setCurrentTab("question-bank");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && currentTab === "question-bank"
                        ? "bg-indigo-50/90 text-indigo-800 dark:bg-indigo-950/60 dark:text-indigo-300 border border-indigo-200/80 dark:border-indigo-800/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab === "question-bank"
                        ? "bg-indigo-600 text-white shadow-xs shadow-indigo-500/25"
                        : "bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400"
                    }`}>
                      <Database className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                          Question Bank
                        </span>
                        <span className="px-1.5 py-0.2 rounded text-[9px] font-extrabold bg-emerald-100 text-emerald-800 dark:bg-emerald-950/80 dark:text-emerald-300 shrink-0">
                          Practice
                        </span>
                      </div>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        Topic-Wise Q&amp;A + Explanations
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Question Bank Practice
                      </span>
                    )}
                  </a>
                  {/* Study Materials (Student) */}
                  <a
                    href="/dashboard/student?tab=study-materials"
                    onClick={(e) => {
                      closeSidebarMobile();
                      if (pathname === "/dashboard/student") {
                        e.preventDefault();
                        window.dispatchEvent(new CustomEvent("switch-tab", { detail: "study-materials" }));
                        window.history.pushState(null, "", "/dashboard/student?tab=study-materials");
                        setCurrentTab("study-materials");
                      }
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/student" && currentTab === "study-materials"
                        ? "bg-purple-50/90 text-purple-800 dark:bg-purple-950/60 dark:text-purple-300 border border-purple-200/80 dark:border-purple-800/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      pathname === "/dashboard/student" && currentTab === "study-materials"
                        ? "bg-purple-600 text-white shadow-xs shadow-purple-500/25"
                        : "bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400"
                    }`}>
                      <BookOpen className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                          Study Materials
                        </span>
                        <span className="px-1.5 py-0.2 rounded text-[9px] font-extrabold bg-purple-100 text-purple-800 dark:bg-purple-950/80 dark:text-purple-300 shrink-0">
                          Notes
                        </span>
                      </div>
                      <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                        PDF &amp; Word Notes Hub
                      </span>
                    </div>
                    {!sidebarCollapsed && (
                      <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                    )}
                    {sidebarCollapsed && (
                      <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                        Study Materials &amp; Notes
                      </span>
                    )}
                  </a>
                  {/* Community & Classroom (Student) */}
                  <div className={`pt-2 pb-1 px-2 text-[10px] font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Community &amp; Classroom
                  </div>
                  <Link
                    href="/dashboard/classrooms"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/classrooms"
                        ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                        : "text-slate-700 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-100/70 dark:hover:bg-slate-800/60 border border-transparent"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center shrink-0">
                      <Users className="h-4 w-4" />
                    </div>
                    <div className={`flex flex-col text-left flex-1 min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      <span className="text-xs font-bold truncate">My Classrooms</span>
                      <span className="text-[9.5px] text-slate-400 truncate">Groups, Notes &amp; Doubts</span>
                    </div>
                    {!sidebarCollapsed && sidebarStats.classroomUnread !== null && sidebarStats.classroomUnread > 0 && (
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-600 text-white shrink-0">
                        {sidebarStats.classroomUnread}
                      </span>
                    )}
                    {!sidebarCollapsed && <ChevronRight className="h-3.5 w-3.5 text-slate-300 shrink-0" />}
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=chats"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-700 dark:text-slate-300 hover:bg-slate-100/70 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-sky-50 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400 flex items-center justify-center shrink-0">
                      <MessageSquare className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 text-xs font-bold ${sidebarCollapsed ? "md:hidden" : ""}`}>Group Chats</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=announcements"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-700 dark:text-slate-300 hover:bg-slate-100/70 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0">
                      <Megaphone className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 text-xs font-bold ${sidebarCollapsed ? "md:hidden" : ""}`}>Announcements</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=assignments"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-700 dark:text-slate-300 hover:bg-slate-100/70 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center shrink-0">
                      <ClipboardList className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 text-xs font-bold ${sidebarCollapsed ? "md:hidden" : ""}`}>My Assignments</span>
                  </Link>
                </div>
              )}
            </div>
          </div>

          {/* SECTION: TEST & CERTIFICATE */}
          {isTeacher && (
            <div className="space-y-1">
              <div className={`text-[10px] font-bold text-slate-400 dark:text-slate-500 px-2 mb-1.5 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                Test &amp; Certificate
              </div>
              {sidebarCollapsed && (
                <div className="hidden md:block w-6 h-0.5 bg-slate-200 dark:bg-slate-800 mx-auto mb-2 rounded" />
              )}

              <div className="space-y-1">
                {/* Mock Test Library */}
                <button 
                  onClick={() => navToTab("mock-tests")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("mock-tests")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <GraduationCap className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Mock Test Library
                  </span>
                  {!sidebarCollapsed && (
                    <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-emerald-100 text-emerald-800 dark:bg-emerald-950/80 dark:text-emerald-300 shrink-0">
                      FREE
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Mock Test Library (Free)
                    </span>
                  )}
                </button>

                {/* Placement Mock Test */}
                <button 
                  onClick={() => navToTab("placement-tests")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("placement-tests")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <Building2 className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Placement Mock Test
                  </span>
                  {!sidebarCollapsed && (
                    <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-blue-100 text-blue-800 dark:bg-blue-950/80 dark:text-blue-300 shrink-0">
                      99 Credits / Free
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Placement Mock Test
                    </span>
                  )}
                </button>

                {/* Study Materials (Teacher) */}
                <button
                  onClick={() => navToTab("study-materials")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("study-materials")
                      ? "bg-purple-50/80 dark:bg-purple-950/40 text-purple-700 dark:text-purple-300 font-bold border-l-4 border-purple-600 shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <BookOpen className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Study Materials
                  </span>
                  {!sidebarCollapsed && (
                    <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-purple-100 text-purple-800 dark:bg-purple-950/80 dark:text-purple-300 shrink-0">
                      PDF/DOCX
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Study Materials &amp; Notes
                    </span>
                  )}
                </button>

                {/* Certificates */}
                <button 
                  onClick={() => navToTab("certificates")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("certificates")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <Award className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Certificates
                  </span>
                  {!sidebarCollapsed && (
                    <span className="px-1.5 py-0.2 rounded text-[10px] font-extrabold bg-amber-100 text-amber-800 dark:bg-amber-950/80 dark:text-amber-300 shrink-0">
                      NEW
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Certificate Management
                    </span>
                  )}
                </button>
              </div>
            </div>
          )}

          {/* SECTION: LIVE & MONITORING */}
          {isTeacher && (
            <div className="space-y-1">
              <div className={`text-[10px] font-bold text-slate-400 dark:text-slate-500 px-2 mb-1.5 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                Live & Monitoring
              </div>
              {sidebarCollapsed && (
                <div className="hidden md:block w-6 h-0.5 bg-slate-200 dark:bg-slate-800 mx-auto mb-2 rounded" />
              )}
              
              <div className="space-y-1">
                {/* Live Proctoring */}
                <button 
                  data-tour="teacher-nav-proctoring"
                  onClick={() => { navToTab("exams"); window.dispatchEvent(new CustomEvent("open-live-monitor")); }}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("proctoring")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-rose-50 dark:bg-rose-950/60 text-rose-600 dark:text-rose-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <Monitor className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Live Proctoring
                  </span>
                  {!sidebarCollapsed && sidebarStats.liveProctoring !== null && sidebarStats.liveProctoring > 0 && (
                    <span className="px-2 py-0.5 rounded-full text-[11px] font-semibold bg-rose-50 text-rose-600 dark:bg-rose-950/80 dark:text-rose-300 shrink-0 flex items-center gap-1">
                      <span className="w-1.5 h-1.5 rounded-full bg-rose-500 animate-pulse" />
                      {sidebarStats.liveProctoring}
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Live Proctoring {sidebarStats.liveProctoring !== null && sidebarStats.liveProctoring > 0 ? `(${sidebarStats.liveProctoring})` : ""}
                    </span>
                  )}
                </button>

                {/* Activity Logs */}
                <button 
                  onClick={() => navToTab("reports")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("logs")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <Clock className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Activity Logs
                  </span>
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Activity Logs
                    </span>
                  )}
                </button>
              </div>
            </div>
          )}

          {/* SECTION: STUDY MATERIAL (Collapsed by default, expandable on demand) */}
          <div className="space-y-1">
            <button
              type="button"
              onClick={() => {
                if (sidebarCollapsed) {
                  closeSidebarMobile();
                  router.push("/dashboard/study-material");
                  return;
                }
                setStudyCategoriesOpen((prev) => !prev);
              }}
              aria-expanded={studyCategoriesOpen}
              className={`group relative w-full flex items-center justify-between gap-2 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                sidebarCollapsed ? "md:justify-center md:px-0" : ""
              } ${
                studyCategoriesOpen
                  ? "bg-purple-50/70 dark:bg-purple-950/40 text-purple-700 dark:text-purple-300"
                  : "text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60"
              }`}
              title={studyCategoriesOpen ? "Hide Study Material Categories" : "Show Study Material Categories"}
            >
              <div className="flex items-center gap-2.5 min-w-0">
                <div className="w-8 h-8 rounded-xl bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400 flex items-center justify-center shrink-0">
                  <Layers className="h-4 w-4" />
                </div>
                {!sidebarCollapsed && (
                  <div className="flex flex-col text-left min-w-0">
                    <span className="text-[11px] font-bold uppercase tracking-wider text-slate-600 dark:text-slate-300 truncate">
                      Study Material Index
                    </span>
                    <span className="text-[9.5px] text-slate-400 dark:text-slate-500 font-medium truncate">
                      {studyCategoriesOpen ? "Click to hide categories" : `Show ${studyCategories.length} categories`}
                    </span>
                  </div>
                )}
              </div>
              {!sidebarCollapsed && (
                <div className="flex items-center gap-1.5 shrink-0">
                  <span className="px-1.5 py-0.5 rounded-full text-[9.5px] font-bold bg-purple-100 text-purple-700 dark:bg-purple-950/80 dark:text-purple-300">
                    {studyCategoriesOpen ? "Hide" : "Show"}
                  </span>
                  {studyCategoriesOpen ? (
                    <ChevronDown className="h-3.5 w-3.5 text-purple-600 dark:text-purple-400" />
                  ) : (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-400" />
                  )}
                </div>
              )}
              {sidebarCollapsed && (
                <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                  Study Materials
                </span>
              )}
            </button>

            {studyCategoriesOpen && !sidebarCollapsed && (
            <div className="space-y-1 pl-1 pt-1">
              {studyCategories.map((cat) => {
                const isSelected = pathname === "/dashboard/study-material" && currentStudyCategory === cat.slug;
                return (
                  <button
                    key={cat.slug}
                    type="button"
                    onClick={() => {
                      closeSidebarMobile();
                      setCurrentStudyCategory(cat.slug);
                      router.push(`/dashboard/study-material?category=${encodeURIComponent(cat.slug)}`);
                    }}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      isSelected
                        ? "bg-purple-50/90 dark:bg-purple-950/50 text-purple-700 dark:text-purple-300 font-bold border-l-4 border-purple-600 shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className={`w-7 h-7 rounded-lg flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                      cat.slug === "company_notes"
                        ? "bg-purple-50 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400"
                        : cat.slug === "dsa"
                        ? "bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400"
                        : cat.slug === "web_development"
                        ? "bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400"
                        : cat.slug === "cloud_computing"
                        ? "bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400"
                        : "bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400"
                    }`}>
                      {renderCategoryIcon(cat.icon, cat.slug)}
                    </div>
                    <span className="truncate text-left flex-1 text-xs font-semibold">
                      {cat.slug === "company_notes" ? "Company Notes" : cat.slug === "dsa" ? "DSA & Problem Solving" : cat.name}
                    </span>
                    {cat.badge && (
                      <span className={`px-1.5 py-0.2 rounded text-[9px] font-extrabold uppercase shrink-0 ${
                        cat.badge === "NEW" || cat.badge_color === "purple"
                          ? "bg-purple-100 text-purple-800 dark:bg-purple-950/80 dark:text-purple-300"
                          : cat.badge === "FREE" || cat.badge_color === "green"
                          ? "bg-emerald-100 text-emerald-800 dark:bg-emerald-950/80 dark:text-emerald-300"
                          : "bg-amber-100 text-amber-800 dark:bg-amber-950/80 dark:text-amber-300"
                      }`}>
                        {cat.badge}
                      </span>
                    )}
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  </button>
                );
              })}
            </div>
            )}
          </div>

          {/* SECTION: ANALYTICS & REPORTS */}
          {isTeacher && (
            <div className="space-y-1">
              <div className={`text-[10px] font-bold text-slate-400 dark:text-slate-500 px-2 mb-1.5 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                Analytics & Reports
              </div>
              {sidebarCollapsed && (
                <div className="hidden md:block w-6 h-0.5 bg-slate-200 dark:bg-slate-800 mx-auto mb-2 rounded" />
              )}
              
              <div className="space-y-1">
                <button 
                  onClick={() => navToTab("reports")}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  } ${
                    isTabActive("reports")
                      ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                      : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <BarChart2 className="h-4 w-4" />
                  </div>
                  <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Results & Gradebook
                  </span>
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Results & Gradebook
                    </span>
                  )}
                </button>
              </div>
            </div>
          )}

          {/* SECTION: SETTINGS & ACCOUNT */}
          <div className="space-y-1">
            <div className={`text-[10px] font-bold text-slate-400 dark:text-slate-500 px-2 mb-1 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
              Settings &amp; Account
            </div>
            {sidebarCollapsed && (
              <div className="hidden md:block w-6 h-0.5 bg-slate-200 dark:bg-slate-800 mx-auto mb-2 rounded" />
            )}

            <div className="space-y-1">
              {/* Recharge Credits (Available for Teachers & Students) */}
              {(isTeacher || role === "student") && (
                <button 
                  onClick={() => { closeSidebarMobile(); setCreditRechargeModalOpen(true); }}
                  className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-medium text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60 transition-all cursor-pointer ${
                    sidebarCollapsed ? "md:justify-center md:px-0" : ""
                  }`}
                >
                  <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                    <Coins className="h-4 w-4" />
                  </div>
                  <span className={`text-xs font-medium text-slate-700 dark:text-slate-200 truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Recharge Credits
                  </span>
                  {!sidebarCollapsed && (
                    <span className="px-2 py-0.5 rounded-full text-[10.5px] font-bold bg-amber-100 text-amber-800 dark:bg-amber-950/80 dark:text-amber-200 shrink-0">
                      {mounted && userCredits !== null ? userCredits.toLocaleString() : "0"}
                    </span>
                  )}
                  {!sidebarCollapsed && (
                    <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                  )}
                  {sidebarCollapsed && (
                    <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                      Recharge Credits ({mounted && userCredits !== null ? userCredits.toLocaleString() : "0"})
                    </span>
                  )}
                </button>
              )}

              {/* Profile & Billing */}
              <button 
                onClick={() => { closeSidebarMobile(); router.push(profileUrl); }}
                className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-medium transition-all cursor-pointer ${
                  sidebarCollapsed ? "md:justify-center md:px-0" : ""
                } ${
                  pathname === "/dashboard/teacher/profile" || pathname === "/dashboard/student/profile"
                    ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                    : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60 border border-transparent"
                }`}
              >
                <div className="w-8 h-8 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                  <Sliders className="h-4 w-4" />
                </div>
                <span className={`text-xs font-medium text-slate-700 dark:text-slate-200 truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                  Profile &amp; Billing
                </span>
                {!sidebarCollapsed && (
                  <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                )}
                {sidebarCollapsed && (
                  <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                    Profile &amp; Billing
                  </span>
                )}
              </button>

              {/* Settings */}
              <button 
                onClick={() => { closeSidebarMobile(); router.push("/dashboard/settings"); }}
                className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-medium transition-all cursor-pointer ${
                  sidebarCollapsed ? "md:justify-center md:px-0" : ""
                } ${
                  pathname === "/dashboard/settings"
                    ? "bg-blue-50/90 text-[#2563EB] dark:bg-blue-950/60 dark:text-[#60A5FA] border border-blue-200/80 dark:border-blue-900/60 font-bold shadow-xs"
                    : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60 border border-transparent"
                }`}
              >
                <div className="w-8 h-8 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 flex items-center justify-center shrink-0 transition-transform group-hover:scale-105">
                  <Settings className="h-4 w-4" />
                </div>
                <span className={`text-xs font-medium text-slate-700 dark:text-slate-200 truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                  Settings
                </span>
                {!sidebarCollapsed && (
                  <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                )}
                {sidebarCollapsed && (
                  <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                    Settings &amp; Personalization
                  </span>
                )}
              </button>

              {/* Notification Feed & History */}
              <button 
                onClick={() => { closeSidebarMobile(); setNotifHistoryModalOpen(true); }}
                className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-medium cursor-pointer transition-all ${
                  notifHistoryModalOpen
                    ? "bg-blue-50 dark:bg-blue-950/40 text-blue-700 dark:text-blue-300 font-bold border border-blue-200/80 dark:border-blue-900/60 shadow-xs"
                    : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60 border border-transparent"
                } ${sidebarCollapsed ? "md:justify-center md:px-0" : ""}`}
              >
                <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                  notifHistoryModalOpen
                    ? "bg-blue-600 text-white shadow-xs"
                    : "bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400"
                }`}>
                  <Bell className="h-4 w-4" />
                </div>
                <span className={`text-xs font-medium text-slate-700 dark:text-slate-200 truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                  Notification History
                </span>
                {!sidebarCollapsed && unreadCount > 0 && (
                  <span className="px-1.5 py-0.2 rounded-full text-[10px] font-bold bg-blue-600 text-white">
                    {unreadCount}
                  </span>
                )}
              </button>

              {/* Help & Support */}
              <button 
                onClick={() => { closeSidebarMobile(); router.push("/dashboard/support"); }}
                className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-medium cursor-pointer transition-all ${
                  pathname === "/dashboard/support"
                    ? "bg-sky-50 dark:bg-sky-950/40 text-sky-700 dark:text-sky-300 font-bold border border-sky-200/80 dark:border-sky-900/60 shadow-xs"
                    : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60 border border-transparent"
                } ${sidebarCollapsed ? "md:justify-center md:px-0" : ""}`}
              >
                <div className={`w-8 h-8 rounded-xl flex items-center justify-center shrink-0 transition-transform group-hover:scale-105 ${
                  pathname === "/dashboard/support"
                    ? "bg-sky-600 text-white shadow-xs"
                    : "bg-sky-50 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400"
                }`}>
                  <HelpCircle className="h-4 w-4" />
                </div>
                <span className={`text-xs font-medium text-slate-700 dark:text-slate-200 truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                  Help &amp; Support
                </span>
                {!sidebarCollapsed && (
                  <ChevronRight className="h-3.5 w-3.5 text-slate-300 dark:text-slate-600 group-hover:text-slate-500 dark:group-hover:text-slate-400 shrink-0 transition-transform group-hover:translate-x-0.5" />
                )}
                {sidebarCollapsed && (
                  <span className="hidden md:block absolute left-full ml-3 px-2.5 py-1 bg-[#0F172A] text-white text-xs font-medium rounded-lg shadow-xl whitespace-nowrap opacity-0 group-hover:opacity-100 pointer-events-none transition-all z-50">
                    Help &amp; Support Desk
                  </span>
                )}
              </button>
            </div>
          </div>
        </nav>

        {/* ══════════════════════════════════════════════════════
            BOTTOM PROFILE & LOGOUT CARD
           ══════════════════════════════════════════════════════ */}
        <div className="p-3 border-t border-slate-200/90 dark:border-slate-800/80 bg-white dark:bg-[#0F172A] shrink-0">
          {/* User Profile Card */}
          <div 
            onClick={() => { closeSidebarMobile(); router.push(profileUrl); }}
            className={`p-2.5 rounded-2xl border border-slate-200/90 dark:border-slate-800 bg-slate-50/80 dark:bg-slate-900/60 hover:bg-slate-100 dark:hover:bg-slate-800/80 transition-all cursor-pointer flex items-center gap-3 ${sidebarCollapsed ? "md:justify-center md:p-1.5" : "justify-between"}`}
            title="View Profile & Settings"
          >
            <div className="flex items-center gap-2.5 overflow-hidden min-w-0">
              <div className="relative shrink-0">
                {mounted && getDisplayAvatarUrl(avatarUrl) && !avatarError ? (
                  <img
                    src={getDisplayAvatarUrl(avatarUrl)!}
                    alt={fullName || "User Avatar"}
                    onError={() => setAvatarError(true)}
                    className="w-9 h-9 rounded-full object-cover border border-slate-200 dark:border-slate-700 shadow-xs"
                  />
                ) : (
                  <div className="w-9 h-9 rounded-full bg-blue-600 text-white font-bold text-xs flex items-center justify-center shadow-xs">
                    {mounted && fullName ? fullName.trim().charAt(0).toUpperCase() : "R"}
                  </div>
                )}
                <span className="absolute bottom-0 right-0 w-2.5 h-2.5 rounded-full bg-emerald-500 ring-2 ring-white dark:ring-slate-900" />
              </div>
              <div className={`text-left min-w-0 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                <div className="text-xs font-bold text-slate-900 dark:text-white truncate">
                  {mounted && fullName ? fullName : "Rohit Shahare"}
                </div>
                <div className="text-[10px] text-slate-500 dark:text-slate-400 font-medium truncate">
                  {mounted && role ? (role === "teacher" ? "Teacher • Testora Quiz" : `${role} • Testora Quiz`) : "Teacher • Testora Quiz"}
                </div>
              </div>
            </div>

            {!sidebarCollapsed && (
              <ChevronRight className="h-4 w-4 text-slate-400 dark:text-slate-500 shrink-0" />
            )}
          </div>

          {/* Sign Out Button */}
          {!sidebarCollapsed ? (
            <button
              onClick={() => {
                closeSidebarMobile();
                logout();
                if (typeof window !== "undefined") {
                  window.location.href = "/login";
                } else {
                  router.replace("/login");
                }
              }}
              className="w-full mt-2.5 py-2.5 px-3 rounded-xl bg-rose-50 hover:bg-rose-100 dark:bg-rose-950/30 dark:hover:bg-rose-950/50 text-rose-600 dark:text-rose-400 text-xs font-semibold border border-rose-200/60 dark:border-rose-900/40 flex items-center justify-center gap-2 transition-all cursor-pointer shadow-2xs"
            >
              <LogOut className="h-4 w-4" />
              <span>Sign Out</span>
            </button>
          ) : (
            <button
              onClick={() => {
                closeSidebarMobile();
                logout();
                if (typeof window !== "undefined") {
                  window.location.href = "/login";
                } else {
                  router.replace("/login");
                }
              }}
              className="w-full mt-2 py-2 flex items-center justify-center rounded-xl text-rose-600 dark:text-rose-400 hover:bg-rose-50 dark:hover:bg-rose-950/40 transition-colors cursor-pointer"
              title="Sign Out"
            >
              <LogOut className="h-4 w-4" />
            </button>
          )}
        </div>
      </aside>

      {/* ══════════════════════════════════════════════════════
          MAIN CONTENT AREA & TOPBAR
         ══════════════════════════════════════════════════════ */}
      <div className="flex-1 flex flex-col h-full min-h-0 overflow-hidden min-w-0">
        {/* Top App Navigation Header */}
        <header className="sticky top-0 z-40 h-14 sm:h-16 border-b border-slate-200 dark:border-[#263449] bg-white/95 dark:bg-[#0F172A]/95 backdrop-blur-md px-2.5 xs:px-3 sm:px-4 md:px-6 flex items-center justify-between shrink-0 shadow-xs transition-colors w-full gap-2">
          
          {/* Left Breadcrumb & Mobile Menu Toggle */}
          <div className="flex items-center gap-1.5 sm:gap-3 min-w-0 flex-1 md:flex-initial">
            {/* Mobile Hamburger Drawer Toggle (3 Horizontal Lines) */}
            <button 
              type="button"
              onClick={() => setSidebarOpen(true)}
              className="md:hidden h-8 w-8 flex items-center justify-center rounded-lg text-slate-700 hover:text-slate-950 dark:text-slate-200 dark:hover:text-white bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 border border-slate-200/80 dark:border-slate-700 cursor-pointer shrink-0 transition-all shadow-2xs active:scale-95"
              aria-label="Open Sidebar Navigation Menu"
              title="Open Navigation Menu"
            >
              <Menu className="h-4.5 w-4.5 stroke-[2.2]" />
            </button>

            {/* Mobile Brand Logo */}
            <Link 
              href={role === "student" ? "/dashboard/student" : role === "teacher" ? "/dashboard/teacher" : "/"} 
              onClick={(e) => {
                if (role === "student" && pathname === "/dashboard/student") {
                  e.preventDefault();
                  window.history.pushState(null, "", "/dashboard/student");
                  window.dispatchEvent(new CustomEvent("switch-tab", { detail: "assigned" }));
                  setCurrentTab("overview");
                  window.scrollTo(0, 0);
                } else if (role === "teacher" && pathname === "/dashboard/teacher") {
                  e.preventDefault();
                  window.history.pushState(null, "", "/dashboard/teacher");
                  window.dispatchEvent(new CustomEvent("switch-tab", { detail: "overview" }));
                  setCurrentTab("overview");
                  window.scrollTo(0, 0);
                }
              }}
              className="md:hidden flex items-center min-w-0 max-w-full overflow-hidden transition-transform active:scale-95" 
              aria-label="Testora Quiz Dashboard"
              title="Testora Quiz Dashboard"
            >
              <AppLogo
                variant="row"
                height={24}
                className="min-w-0"
                imgClassName="max-h-5 sm:max-h-[24px] max-w-[96px] sm:max-w-none w-auto"
                showBadge={false}
              />
            </Link>

            {/* Desktop Expand Sidebar button when sidebar is collapsed */}
            {sidebarCollapsed && (
              <button 
                type="button"
                onClick={toggleSidebarCollapsed}
                className="hidden md:flex p-1.5 rounded-lg border border-slate-200 dark:border-[#263449] text-slate-500 hover:text-slate-900 dark:text-slate-400 dark:hover:text-white hover:bg-slate-100 dark:hover:bg-slate-800 transition-colors cursor-pointer shrink-0"
                title="Expand Sidebar"
              >
                <ChevronsRight className="h-4 w-4" />
              </button>
            )}

            {/* Desktop & Tablet Full Breadcrumb Hierarchy */}
            <nav aria-label="Breadcrumb" className="hidden md:flex items-center min-w-0">
              <ol className="flex items-center gap-1.5 md:gap-2 text-xs md:text-[13px] text-slate-500 dark:text-slate-400 min-w-0 flex-nowrap">
                {breadcrumbItems.map((item, idx) => {
                  const isLast = idx === breadcrumbItems.length - 1;
                  return (
                    <li key={idx} className="flex items-center gap-1.5 md:gap-2 shrink-0 max-w-[190px] md:max-w-none truncate">
                      {idx > 0 && (
                        <span className="text-slate-300 dark:text-slate-600 text-xs shrink-0 select-none" aria-hidden="true">
                          /
                        </span>
                      )}
                      {item.isCurrent || isLast ? (
                        <span 
                          className="font-bold text-slate-900 dark:text-slate-100 truncate select-none"
                          aria-current="page"
                        >
                          {item.label}
                        </span>
                      ) : item.onClick ? (
                        <button
                          type="button"
                          onClick={item.onClick}
                          className="font-medium text-slate-500 dark:text-slate-400 hover:text-[#2563EB] dark:hover:text-[#60A5FA] transition-colors cursor-pointer select-none focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB] rounded px-1 -mx-1 truncate"
                        >
                          {item.label}
                        </button>
                      ) : (
                        <Link
                          href={item.href || "/"}
                          className="inline-flex items-center gap-1.5 font-medium text-slate-500 dark:text-slate-400 hover:text-[#2563EB] dark:hover:text-[#60A5FA] transition-colors cursor-pointer select-none focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#2563EB] rounded px-1 -mx-1 truncate"
                        >
                          {idx === 0 && (
                            <Home className="h-3.5 w-3.5 text-slate-400 dark:text-slate-500 shrink-0" />
                          )}
                          <span>{item.label}</span>
                        </Link>
                      )}
                    </li>
                  );
                })}
              </ol>
            </nav>
          </div>

          {/* Center Search Input with Ctrl+K shortcut matching reference image */}
          <div className="hidden lg:flex items-center flex-1 max-w-xs xl:max-w-md mx-3 xl:mx-6 min-w-0">
            <div className="relative w-full">
              <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 h-3.5 w-3.5 text-[#64748B] dark:text-[#A3B1C6]" />
              <input 
                type="text" 
                placeholder="Search assessments, candidates, cohorts, questions..." 
                className="w-full bg-[#F8FAFC] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-xl pl-9 pr-16 py-2 text-xs text-[#111827] dark:text-[#F1F5F9] placeholder-[#64748B] dark:placeholder-[#A3B1C6] focus:outline-none focus:ring-1 focus:ring-[#2563EB] transition-all"
              />
              <span className="absolute right-3 top-1/2 -translate-y-1/2 px-1.5 py-0.5 text-[10px] font-medium text-slate-400 bg-slate-100 dark:bg-slate-800 rounded border border-slate-200 dark:border-slate-700 pointer-events-none select-none">
                Ctrl + K
              </span>
            </div>
          </div>

          {/* Right Action Menu: Credit Wallet, Help, Notifications, Theme Toggle */}
          <div className="flex items-center gap-1 sm:gap-2 shrink-0">
            {/* Credit Wallet Pill (Teachers, Admins, and Students) */}
            {(isTeacher || role === "student" || (mounted && userCredits !== null && userCredits > 0)) && (
              <button
                type="button"
                onClick={() => {
                  setCreditRechargeModalOpen(true);
                }}
                className="h-8 sm:h-9 flex items-center gap-1 sm:gap-1.5 px-2 sm:px-3 rounded-lg sm:rounded-xl bg-amber-500/10 text-amber-700 dark:bg-amber-500/15 dark:text-amber-300 border border-amber-300/60 dark:border-amber-800/60 text-[11px] sm:text-xs font-bold hover:bg-amber-500/20 transition-all cursor-pointer shadow-2xs whitespace-nowrap shrink-0"
                title="Prepaid Credit Balance — Click to Recharge"
              >
                <Coins className="h-3.5 w-3.5 text-amber-500 shrink-0" />
                <span className="font-extrabold text-[11px] sm:text-xs">{mounted && userCredits !== null ? userCredits.toLocaleString() : "0"}</span>
                <span className="hidden sm:inline font-medium">Credits</span>
                {(isTeacher || role === "student") && (
                  <span className="text-[10px] font-extrabold px-1 rounded bg-amber-500/20 text-amber-800 dark:text-amber-200 shrink-0 leading-tight">+</span>
                )}
              </button>
            )}

            {/* Guided Onboarding Tour Launcher */}
            <TourLauncherButton variant="header" />

            {/* Help & Support (Desktop & Tablet only; mobile has it in drawer) */}
            <Link 
              href="/dashboard/support"
              className="hidden sm:flex p-1.5 sm:p-2 rounded-xl text-[#64748B] dark:text-[#A3B1C6] hover:text-[#111827] dark:hover:text-[#F1F5F9] hover:bg-[#F1F5F9] dark:hover:bg-[#17243A] transition-colors"
              title="Testora Quiz Help & Support"
            >
              <HelpCircle className="h-4 w-4 sm:h-4.5 sm:w-4.5" />
            </Link>

            {/* Notification Bell */}
            <div ref={notifRef} className="relative">
              <button 
                type="button"
                onClick={() => setNotifOpen(!notifOpen)}
                className="h-8 w-8 sm:h-9 sm:w-9 flex items-center justify-center rounded-lg sm:rounded-xl text-[#64748B] dark:text-[#A3B1C6] hover:text-[#111827] dark:hover:text-[#F1F5F9] hover:bg-[#F1F5F9] dark:hover:bg-[#17243A] relative transition-colors cursor-pointer" 
                title="Notifications"
                aria-expanded={notifOpen}
                aria-haspopup="dialog"
              >
                <Bell className="h-4 w-4 sm:h-4.5 sm:w-4.5" />
                {unreadCount > 0 && (
                  <span className="absolute top-1 right-1 h-3.5 w-3.5 rounded-full bg-[#2563EB] text-white text-[8px] font-bold flex items-center justify-center shadow-xs">
                    {unreadCount > 9 ? "9+" : unreadCount}
                  </span>
                )}
              </button>

              {/* Notification Flyout */}
              {notifOpen && (
                <>
                  <div 
                    className="fixed inset-0 z-40 cursor-pointer"
                    onPointerDown={() => setNotifOpen(false)}
                    onTouchStart={() => setNotifOpen(false)}
                    onClick={() => setNotifOpen(false)}
                    aria-hidden="true"
                  />
                  <div className="fixed sm:absolute inset-x-3 sm:inset-x-auto sm:right-0 top-16 sm:top-auto sm:mt-2 w-auto sm:w-96 bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-2xl z-50 overflow-hidden animate-in fade-in duration-200">
                  <div className="p-3.5 border-b border-[#E2E8F0] dark:border-[#263449] flex items-center justify-between gap-2 bg-[#F8FAFC] dark:bg-[#0F172A]">
                    <div className="flex items-center gap-2 min-w-0">
                      <Bell className="h-4 w-4 text-[#2563EB] shrink-0" />
                      <span className="text-xs font-bold text-[#111827] dark:text-[#F1F5F9]">Notifications</span>
                      {unreadCount > 0 && (
                        <span className="text-[10px] bg-blue-100 text-[#1E3A8A] dark:bg-blue-950/60 dark:text-[#60A5FA] px-2 py-0.5 rounded-full font-bold shrink-0">
                          {unreadCount} new
                        </span>
                      )}
                    </div>
                    <div className="flex items-center gap-2 shrink-0">
                      {unreadCount > 0 && (
                        <button 
                          type="button"
                          onClick={markAllRead}
                          className="text-[11px] text-[#2563EB] hover:underline font-semibold cursor-pointer"
                        >
                          Mark all read
                        </button>
                      )}
                      <button
                        type="button"
                        onClick={() => setNotifOpen(false)}
                        className="p-1 rounded-lg text-slate-400 hover:text-slate-700 dark:hover:text-slate-200 hover:bg-slate-200/70 dark:hover:bg-slate-800 cursor-pointer"
                        aria-label="Close notifications"
                        title="Close notifications"
                      >
                        <X className="h-4 w-4" />
                      </button>
                    </div>
                  </div>

                  <div className="max-h-80 overflow-y-auto divide-y divide-[#E2E8F0]/60 dark:divide-[#263449]">
                    {notifications.length === 0 ? (
                      <div className="p-8 text-center text-xs text-[#64748B] dark:text-[#A3B1C6]">
                        <Bell className="h-6 w-6 mx-auto mb-2 opacity-30" />
                        <span>No new notifications</span>
                      </div>
                    ) : (
                      notifications.map((n) => (
                        <div 
                          key={n.id} 
                          className={`p-3.5 text-xs transition-all hover:bg-[#F8FAFC] dark:hover:bg-[#17243A] flex items-start justify-between gap-2.5 ${
                            !n.is_read ? "bg-[#EFF6FF] dark:bg-[#172B4D]/60 font-medium" : ""
                          }`}
                        >
                          <div className="space-y-1 flex-1 min-w-0">
                            <div className="flex items-center justify-between gap-1">
                              <div className="flex items-center gap-1.5 min-w-0">
                                <span className="font-semibold text-[#111827] dark:text-[#F1F5F9] truncate">{n.title}</span>
                                {n.is_universal && (
                                  <span className="inline-flex items-center gap-0.5 px-1.5 py-0.2 rounded-full text-[8.5px] font-bold bg-sky-100 dark:bg-sky-950/80 text-sky-700 dark:text-sky-300 border border-sky-300/50 shrink-0">
                                    <Globe className="w-2 h-2" />
                                    <span>Live</span>
                                  </span>
                                )}
                              </div>
                              <span className="text-[10px] text-[#64748B] dark:text-[#A3B1C6] shrink-0">
                                {n.created_at ? new Date(n.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : ''}
                              </span>
                            </div>
                            <p className="text-[11px] text-[#64748B] dark:text-[#A3B1C6] leading-relaxed break-words">{n.message}</p>
                            {n.link && (
                              <a 
                                href={n.link}
                                onClick={() => { markRead(n.id); setNotifOpen(false); }}
                                className="inline-flex items-center gap-1 text-[11px] text-[#2563EB] hover:underline font-medium mt-1"
                              >
                                <span>View details</span>
                                <ExternalLink className="w-2.5 h-2.5" />
                              </a>
                            )}
                          </div>
                          {!n.is_read && (
                            <button 
                              onClick={() => markRead(n.id)}
                              className="h-2 w-2 rounded-full bg-[#2563EB] hover:scale-125 transition-all shrink-0 mt-1.5 cursor-pointer"
                              title="Mark read"
                            />
                          )}
                        </div>
                      ))
                    )}
                  </div>

                  {/* Flyout Footer: Full Notification History Link */}
                  <div className="p-2.5 bg-[#F8FAFC] dark:bg-[#0F172A] border-t border-[#E2E8F0] dark:border-[#263449] text-center">
                    <button
                      onClick={() => {
                        setNotifOpen(false);
                        setNotifHistoryModalOpen(true);
                      }}
                      className="w-full py-1.5 px-3 rounded-xl bg-blue-50 hover:bg-blue-100 dark:bg-blue-950/60 dark:hover:bg-blue-900/60 text-[#2563EB] dark:text-[#60A5FA] text-xs font-bold transition-all flex items-center justify-center gap-1.5 cursor-pointer border border-blue-200/80 dark:border-blue-800"
                    >
                      <Bell className="w-3.5 h-3.5 text-blue-600 dark:text-blue-400" />
                      <span>View Full Notification History →</span>
                    </button>
                  </div>
                  </div>
                  {/* COMMUNITY & CLASSROOM (Teacher) */}
                  <div className={`pt-2 pb-1 px-2 text-[10px] font-bold text-slate-400 dark:text-slate-500 uppercase tracking-wider ${sidebarCollapsed ? "md:hidden" : ""}`}>
                    Community &amp; Classroom
                  </div>
                  <Link
                    href="/dashboard/classrooms"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-2 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } ${
                      pathname === "/dashboard/classrooms"
                        ? "bg-blue-50/80 dark:bg-blue-950/40 text-[#2563EB] dark:text-[#60A5FA] font-bold border-l-4 border-[#2563EB] shadow-2xs"
                        : "text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800/60"
                    }`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center shrink-0">
                      <Users className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>
                      My Classrooms
                    </span>
                    {!sidebarCollapsed && sidebarStats.classroomUnread !== null && sidebarStats.classroomUnread > 0 && (
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-600 text-white shrink-0">
                        {sidebarStats.classroomUnread}
                      </span>
                    )}
                    {!sidebarCollapsed && <ChevronRight className="h-3.5 w-3.5 text-slate-300 shrink-0" />}
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=chats"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-sky-50 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400 flex items-center justify-center shrink-0">
                      <MessageSquare className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Group Chats</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=announcements"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-amber-50 dark:bg-amber-950/60 text-amber-600 dark:text-amber-400 flex items-center justify-center shrink-0">
                      <Megaphone className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Announcements</span>
                  </Link>
                  <Link
                    href="/dashboard/classrooms?view=assignments"
                    onClick={closeSidebarMobile}
                    className={`group relative w-full flex items-center gap-2.5 px-2.5 py-1.5 rounded-xl text-xs font-semibold transition-all cursor-pointer ${
                      sidebarCollapsed ? "md:justify-center md:px-0" : ""
                    } text-slate-600 dark:text-slate-300 hover:bg-slate-50 dark:hover:bg-slate-800/60`}
                  >
                    <div className="w-8 h-8 rounded-xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center shrink-0">
                      <ClipboardList className="h-4 w-4" />
                    </div>
                    <span className={`truncate text-left flex-1 ${sidebarCollapsed ? "md:hidden" : ""}`}>Assignments</span>
                  </Link>
                </>
              )}
            </div>

            {/* Universal Theme Toggle (Light / Dark / System Default) */}
            <ThemeToggle className="!w-8 !h-8 sm:!w-9 sm:!h-9 !rounded-lg sm:!rounded-xl shrink-0" />

            {/* Topbar User Profile Card matching reference image */}
            <div className="relative sm:ml-1 sm:pl-2 sm:border-l border-slate-200 dark:border-slate-800 flex items-center shrink-0">
              <Link
                href={profileUrl}
                className="flex items-center gap-2 sm:p-1 rounded-full sm:rounded-xl hover:bg-slate-100 dark:hover:bg-slate-800/80 transition-colors group cursor-pointer"
                title="View Profile & Settings"
              >
                {mounted && getDisplayAvatarUrl(avatarUrl) && !avatarError ? (
                  <img
                    src={getDisplayAvatarUrl(avatarUrl)!}
                    alt={fullName || "User Avatar"}
                    onError={() => setAvatarError(true)}
                    className="h-8 w-8 rounded-full object-cover border border-slate-200 dark:border-slate-700 shadow-xs shrink-0"
                  />
                ) : (
                  <div className="h-8 w-8 rounded-full bg-blue-600 text-white font-bold text-xs flex items-center justify-center shadow-xs shrink-0">
                    {mounted && fullName ? fullName.trim().charAt(0).toUpperCase() : "R"}
                  </div>
                )}
                <div className="hidden lg:block text-left select-none min-w-0">
                  <div className="text-xs font-bold text-slate-900 dark:text-white truncate leading-tight group-hover:text-blue-600 transition-colors">
                    {mounted && fullName ? fullName : "Rohit Shahare"}
                  </div>
                  <div className="text-[10px] text-slate-500 dark:text-slate-400 font-medium capitalize truncate">
                    {mounted && role ? (role === "teacher" ? "Teacher" : role) : "Teacher"}
                  </div>
                </div>
              </Link>
            </div>
          </div>
        </header>

        {/* Main Content Body */}
        <main className="flex-1 min-h-0 overflow-y-auto overscroll-y-contain p-3 sm:p-4 md:p-6 bg-[#F8FAFC] dark:bg-[#0B1120] bg-texture-dots">
          {children}
        </main>
      </div>

      {/* Credit Recharge Modal */}
      <CreditRechargeModal
        isOpen={creditRechargeModalOpen}
        initialPackageId={rechargePackageId}
        onClose={() => {
          setCreditRechargeModalOpen(false);
          setRechargePackageId(null);
        }}
        onRechargeSuccess={(newBal) => {
          setUserCredits(newBal);
        }}
      />

      {/* Notification History Modal */}
      <NotificationHistoryModal
        isOpen={notifHistoryModalOpen}
        onClose={() => setNotifHistoryModalOpen(false)}
        token={token}
        onNotificationRead={fetchNotifications}
      />

      {/* Floating Testora AI Assistant / Chatbot for Instant Guidance & Testing */}
      <AIAgentGuideWidget />

      {/* Smart Interactive Role-Based Onboarding & Guided Tour System */}
      <OnboardingHost />
    </div>
  );
}
