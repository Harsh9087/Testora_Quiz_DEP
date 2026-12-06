"use client";

import React, { useState, useEffect } from "react";
import { useSearchParams, useRouter } from "next/navigation";
import Link from "next/link";
import {
  BookOpen,
  Search,
  Filter,
  Download,
  Eye,
  Lock,
  Unlock,
  CheckCircle2,
  Sparkles,
  Building2,
  Code2,
  Monitor,
  Cloud,
  FolderOpen,
  FileText,
  Coins,
  ArrowRight,
  ArrowLeft,
  ExternalLink,
  ChevronRight,
  Loader2,
  AlertCircle,
  X,
  Plus,
  Trash2,
  Upload,
  Calculator,
  Brain,
  Terminal,
  Cpu,
  Briefcase,
  Bookmark,
  Share2,
  ChevronLeft
} from "lucide-react";
import { apiFetch, API_BASE, getApiBase } from "../../../../lib/api";
import { useAuthStore } from "../../../../store/authStore";
import { ShareToClassroomModal } from "../../classrooms/_components/ShareToClassroomModal";

export interface StudyMaterialItem {
  id: string;
  title: string;
  description?: string;
  category: string;
  category_display: string;
  file_type: string;
  file_size_mb?: number;
  pages_count?: number;
  is_paid: boolean;
  credit_cost: number;
  badge_text?: string;
  badge_color?: string;
  is_published?: boolean;
  created_by_id?: string | null;
  can_manage?: boolean;
  downloads_count: number;
  views_count: number;
  is_unlocked: boolean;
  is_bookmarked?: boolean;
  file_url?: string | null;
  docx_url?: string | null;
  docx_size_mb?: number;
  exam_name?: string | null;
  company_name?: string | null;
  subject?: string | null;
  difficulty?: string | null;
  created_at?: string;
}

export const CATEGORY_TABS = [
  { slug: "all", name: "All Study Materials", icon: "FolderOpen", badge: "FREE", badge_color: "green" },
  { slug: "quantitative_aptitude", name: "Quantitative Aptitude", icon: "Calculator", badge: "CORE", badge_color: "blue" },
  { slug: "logical_reasoning", name: "Logical Reasoning", icon: "Brain", badge: "CORE", badge_color: "purple" },
  { slug: "verbal_ability", name: "Verbal Ability & English", icon: "BookOpen", badge: "CORE", badge_color: "green" },
  { slug: "programming_coding", name: "Programming & Coding", icon: "Terminal", badge: "CORE", badge_color: "blue" },
  { slug: "cs_it", name: "Computer Science & IT", icon: "Cpu", badge: "TECH", badge_color: "indigo" },
  { slug: "company_notes", name: "Company Placement Prep", icon: "Building2", badge: "HOT", badge_color: "purple" },
  { slug: "cat_mba", name: "CAT & MBA Entrance", icon: "Award", badge: "MBA", badge_color: "amber" },
  { slug: "gate_prep", name: "GATE Preparation", icon: "Cpu", badge: "ENG", badge_color: "indigo" },
  { slug: "jee_prep", name: "JEE Main & Advanced", icon: "Sparkles", badge: "JEE", badge_color: "blue" },
  { slug: "neet_prep", name: "NEET UG Preparation", icon: "BookOpen", badge: "MED", badge_color: "green" },
  { slug: "ugc_net", name: "UGC NET & SET", icon: "Award", badge: "NET", badge_color: "purple" },
  { slug: "govt_exams", name: "UPSC, MPSC, SSC & Banking", icon: "Briefcase", badge: "GOVT", badge_color: "amber" },
  { slug: "interview_career", name: "Interview, Resume & Career", icon: "Briefcase", badge: "CAREER", badge_color: "green" },
];

export function StudyMaterialContent({ embedded = false }: { embedded?: boolean }) {
  const router = useRouter();
  const searchParams = useSearchParams();
  const categoryParam = searchParams.get("category") || "all";

  const { token, role } = useAuthStore();
  const [categoriesList, setCategoriesList] = useState<any[]>(CATEGORY_TABS);
  const [selectedCategory, setSelectedCategory] = useState<string>(categoryParam);
  const [paidFilter, setPaidFilter] = useState<"all" | "free" | "paid">("all");
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [materials, setMaterials] = useState<StudyMaterialItem[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [userBalance, setUserBalance] = useState<number | null>(null);
  const [page, setPage] = useState<number>(1);
  const [totalNotes, setTotalNotes] = useState<number>(0);
  const [libraryTotalNotes, setLibraryTotalNotes] = useState<number>(0);
  const [totalPages, setTotalPages] = useState<number>(1);
  const [bookmarkedOnly, setBookmarkedOnly] = useState<boolean>(false);
  const [shareNoteTarget, setShareNoteTarget] = useState<StudyMaterialItem | null>(null);
  const [openDownloadId, setOpenDownloadId] = useState<string | null>(null);

  // Unlock Modal State
  const [unlockTarget, setUnlockTarget] = useState<StudyMaterialItem | null>(null);
  const [unlocking, setUnlocking] = useState<boolean>(false);
  const [unlockError, setUnlockError] = useState<string | null>(null);

  // PDF Preview & Online Reader Modal State
  const [previewTarget, setPreviewTarget] = useState<StudyMaterialItem | null>(null);
  const [previewMode, setPreviewMode] = useState<"reader" | "pdf">("reader");
  const [readerPages, setReaderPages] = useState<{ page: number; text: string }[]>([]);
  const [loadingReader, setLoadingReader] = useState(false);

  // Teacher / Admin Upload & Delete Note State
  const canAuthorNotes = role === "teacher" || role === "super_admin" || role === "inst_admin" || role === "admin";
  const [showUploadModal, setShowUploadModal] = useState(false);
  const [uploadingFile, setUploadingFile] = useState(false);
  const [savingNote, setSavingNote] = useState(false);
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [newTitle, setNewTitle] = useState("");
  const [newDesc, setNewDesc] = useState("");
  const [newCategory, setNewCategory] = useState("quantitative_aptitude");
  const [newIsPaid, setNewIsPaid] = useState(false);
  const [newCreditCost, setNewCreditCost] = useState(0);
  const [newFileUrl, setNewFileUrl] = useState("");
  const [newFileType, setNewFileType] = useState("pdf");
  const [newFileSizeMb, setNewFileSizeMb] = useState(0.5);
  const [newPagesCount, setNewPagesCount] = useState(2);
  const [deleteTarget, setDeleteTarget] = useState<StudyMaterialItem | null>(null);
  const [deletingNote, setDeletingNote] = useState(false);

  // Close download format menu on outside click or Escape
  useEffect(() => {
    if (!openDownloadId) return;
    const onDocClick = () => setOpenDownloadId(null);
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOpenDownloadId(null);
    };
    document.addEventListener("click", onDocClick);
    window.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("click", onDocClick);
      window.removeEventListener("keydown", onKey);
    };
  }, [openDownloadId]);

  // Close preview modal on Escape & load structured reader pages
  useEffect(() => {
    if (!previewTarget) {
      setReaderPages([]);
      return;
    }
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") setPreviewTarget(null);
    };
    window.addEventListener("keydown", handleKeyDown);

    const activeToken =
      token ||
      (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);
    setLoadingReader(true);
    apiFetch(`/study-materials/${previewTarget.id}/reader${activeToken ? `?token=${encodeURIComponent(activeToken)}` : ""}`, {
      token: activeToken || undefined,
    })
      .then((res) => (res.ok ? res.json() : null))
      .then((data) => {
        if (data && Array.isArray(data.pages) && data.pages.length > 0) {
          setReaderPages(data.pages);
          setPreviewMode("reader");
        } else {
          setReaderPages([]);
          setPreviewMode("pdf");
        }
      })
      .catch(() => {
        setReaderPages([]);
        setPreviewMode("pdf");
      })
      .finally(() => setLoadingReader(false));

    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [previewTarget, token]);

  // Fetch dynamic categories from backend
  const fetchCategories = async () => {
    try {
      const res = await apiFetch("/study-materials/categories");
      if (res.ok) {
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) {
          // Put "all" at the front or match order
          const sorted = [...data].sort((a, b) => (a.slug === "all" ? -1 : b.slug === "all" ? 1 : 0));
          setCategoriesList(sorted);
          const allEntry = sorted.find((c: any) => c.slug === "all");
          const sumNonAll = sorted
            .filter((c: any) => c.slug !== "all")
            .reduce((acc: number, c: any) => acc + (Number(c.count) || 0), 0);
          const overallCount = (allEntry && Number(allEntry.count) > 0 ? Number(allEntry.count) : 0) || sumNonAll;
          if (overallCount > 0) {
            setLibraryTotalNotes(overallCount);
          }
        }
      }
    } catch {}
  };

  useEffect(() => {
    fetchCategories();
  }, []);

  useEffect(() => {
    setSelectedCategory(categoryParam);
  }, [categoryParam]);

  const fetchMaterials = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      params.append("page", String(page));
      params.append("limit", "18");
      if (selectedCategory && selectedCategory !== "all") {
        params.append("category", selectedCategory);
      }
      if (paidFilter === "free") {
        params.append("is_paid", "false");
      } else if (paidFilter === "paid") {
        params.append("is_paid", "true");
      }
      if (bookmarkedOnly) {
        params.append("bookmarked_only", "true");
      }
      if (searchQuery.trim()) {
        params.append("search", searchQuery.trim());
      }

      const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);
      const res = await apiFetch(`/study-materials/catalog?${params.toString()}`, {
        token: activeToken || undefined
      });

      if (res.ok) {
        const data = await res.json();
        setMaterials(Array.isArray(data?.items) ? data.items : Array.isArray(data) ? data : []);
        const fetchedTotal = typeof data?.total === "number" ? data.total : (Array.isArray(data) ? data.length : 0);
        setTotalNotes(fetchedTotal);
        if (selectedCategory === "all" && paidFilter === "all" && !bookmarkedOnly && !searchQuery.trim() && fetchedTotal > 0) {
          setLibraryTotalNotes(fetchedTotal);
        }
        setTotalPages(typeof data?.total_pages === "number" ? data.total_pages : 1);
      }
    } catch (err) {
      console.error("Failed to fetch study materials:", err);
    } finally {
      setLoading(false);
    }
  };

  const fetchBalance = async () => {
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);
    if (!activeToken) return;
    try {
      const res = await apiFetch("/payments/credits/balance", { token: activeToken });
      if (res.ok) {
        const data = await res.json();
        setUserBalance(data.credits_balance ?? 0);
      }
    } catch {}
  };

  useEffect(() => {
    setPage(1);
  }, [selectedCategory, paidFilter, bookmarkedOnly, searchQuery]);

  useEffect(() => {
    fetchMaterials();
    fetchBalance();
  }, [selectedCategory, paidFilter, bookmarkedOnly, searchQuery, page]);

  // Handle Tab Switch
  const handleCategorySelect = (slug: string) => {
    setSelectedCategory(slug);
    const newParams = new URLSearchParams(window.location.search);
    if (slug === "all") {
      newParams.delete("category");
    } else {
      newParams.set("category", slug);
    }
    const basePath = typeof window !== "undefined" ? window.location.pathname : "/dashboard/study-material";
    router.replace(`${basePath}${newParams.toString() ? `?${newParams.toString()}` : ""}`);
  };

  // Handle Unlocking
  const handleConfirmUnlock = async () => {
    if (!unlockTarget) return;
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);
    if (!activeToken) {
      router.push("/login");
      return;
    }

    try {
      setUnlocking(true);
      setUnlockError(null);
      const res = await apiFetch(`/study-materials/${unlockTarget.id}/unlock`, {
        method: "POST",
        token: activeToken
      });

      if (res.ok) {
        const data = await res.json();
        if (data.new_balance !== undefined) {
          setUserBalance(data.new_balance);
          window.dispatchEvent(new CustomEvent("credits-updated", { detail: data.new_balance }));
          window.dispatchEvent(new CustomEvent("refresh-sidebar-stats"));
        }
        // Update local state to show unlocked
        setMaterials((prev) =>
          prev.map((m) =>
            m.id === unlockTarget.id
              ? { ...m, is_unlocked: true, file_url: data.download_url || m.file_url }
              : m
          )
        );
        const unlockedItem = { ...unlockTarget, is_unlocked: true, file_url: data.download_url };
        setUnlockTarget(null);
        // Automatically open the preview
        setPreviewTarget(unlockedItem);
      } else {
        const err = await res.json().catch(() => ({}));
        setUnlockError(err.detail || "Failed to unlock notes. Please verify your credits.");
      }
    } catch (err: any) {
      setUnlockError(err.message || "Network error while unlocking notes.");
    } finally {
      setUnlocking(false);
    }
  };

  const getActiveToken = () =>
    token ||
    (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);

  const getFullDownloadUrl = (url?: string | null, materialId?: string, forceDownload = false) => {
    if (!url) return "#";
    if (url.startsWith("http://") || url.startsWith("https://")) {
      if (!url.includes("api.testoraquiz.com/static/") && !url.includes("/api/v1/study-materials/")) {
        return url;
      }
    }
    const base = getApiBase();
    const activeToken = getActiveToken();
    if (materialId && (url.includes("/study-materials/") || url.startsWith("/static/study_materials/"))) {
      const qs = new URLSearchParams();
      if (forceDownload) qs.set("download", "1");
      if (activeToken) qs.set("token", activeToken);
      const qStr = qs.toString();
      return `${base}/api/v1/study-materials/${materialId}/file${qStr ? `?${qStr}` : ""}`;
    }
    return `${base}${url.startsWith("/") ? "" : "/"}${url}`;
  };

  const getPreviewUrl = (material: StudyMaterialItem) => {
    const url = material.file_url;
    if (!url) return "";
    if (url.includes("drive.google.com")) {
      const match = url.match(/\/file\/d\/([a-zA-Z0-9_-]+)/);
      if (match && match[1]) {
        return `https://drive.google.com/file/d/${match[1]}/preview`;
      }
    }
    return `${getFullDownloadUrl(url, material.id, false)}#view=FitH`;
  };

  const getDirectDownloadUrl = (material: StudyMaterialItem) => {
    const url = material.file_url;
    if (!url) return "#";
    if (url.includes("drive.google.com")) {
      const match = url.match(/\/file\/d\/([a-zA-Z0-9_-]+)/);
      if (match && match[1]) {
        return `https://drive.google.com/uc?export=download&id=${match[1]}`;
      }
      return url;
    }
    return getFullDownloadUrl(url, material.id, true);
  };

  const handleDownload = (material: StudyMaterialItem, format: "pdf" | "docx" = "pdf") => {
    const activeToken = getActiveToken();
    const qs = new URLSearchParams({ download: "1", format });
    if (activeToken) qs.set("token", activeToken);
    const fullUrl =
      format === "docx"
        ? `${getApiBase()}/api/v1/study-materials/${material.id}/file?${qs.toString()}`
        : getDirectDownloadUrl(material);
    if (fullUrl && fullUrl !== "#") {
      window.open(fullUrl, "_blank", "noopener,noreferrer");
      setMaterials((prev) =>
        prev.map((m) => (m.id === material.id ? { ...m, downloads_count: (m.downloads_count || 0) + 1 } : m))
      );
    }
  };

  const handleToggleBookmark = async (material: StudyMaterialItem) => {
    const activeToken = getActiveToken();
    if (!activeToken) return;
    const res = await apiFetch(`/study-materials/${material.id}/bookmark`, {
      method: "POST",
      token: activeToken,
    });
    if (res.ok) {
      const d = await res.json();
      setMaterials((prev) =>
        prev.map((m) => (m.id === material.id ? { ...m, is_bookmarked: Boolean(d.is_bookmarked) } : m))
      );
    }
  };

  const handleFileUpload = async (file: File) => {
    const activeToken = getActiveToken();
    if (!activeToken) return;
    setUploadError(null);
    setUploadingFile(true);
    try {
      const formData = new FormData();
      formData.append("file", file);
      const base = getApiBase();
      const res = await fetch(`${base}/api/v1/study-materials/upload-file`, {
        method: "POST",
        headers: { Authorization: `Bearer ${activeToken}` },
        body: formData,
      });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        setUploadError(err.detail || "File upload failed. Check file type (.pdf, .docx, .txt, .md) and size (<=25MB).");
        return;
      }
      const data = await res.json();
      setNewFileUrl(data.file_url || "");
      setNewFileType(data.file_type || "pdf");
      setNewFileSizeMb(data.file_size_mb || 0.5);
      setNewPagesCount(data.pages_count || 2);
      if (!newTitle.trim()) {
        setNewTitle(file.name.replace(/\.[^.]+$/, "").replace(/[_-]+/g, " "));
      }
    } catch (e: any) {
      setUploadError(e?.message || "Network error during upload.");
    } finally {
      setUploadingFile(false);
    }
  };

  const handleCreateNote = async (e: React.FormEvent) => {
    e.preventDefault();
    const activeToken = getActiveToken();
    if (!activeToken) return;
    if (!newTitle.trim() || !newFileUrl.trim()) {
      setUploadError("Please upload a valid study note file and enter a title.");
      return;
    }
    setSavingNote(true);
    setUploadError(null);
    try {
      const res = await apiFetch("/study-materials/", {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({
          title: newTitle.trim(),
          description: newDesc.trim() || null,
          category: newCategory,
          file_url: newFileUrl.trim(),
          file_type: newFileType,
          file_size_mb: newFileSizeMb,
          pages_count: newPagesCount,
          is_paid: newIsPaid,
          credit_cost: newIsPaid ? Math.max(1, Number(newCreditCost) || 0) : 0,
          is_published: true,
        }),
      });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        setUploadError(err.detail || "Failed to publish study material.");
        return;
      }
      setShowUploadModal(false);
      setNewTitle("");
      setNewDesc("");
      setNewFileUrl("");
      setNewIsPaid(false);
      setNewCreditCost(0);
      await Promise.all([fetchCategories(), fetchMaterials()]);
    } catch (e: any) {
      setUploadError(e?.message || "Network error while saving study material.");
    } finally {
      setSavingNote(false);
    }
  };

  const handleConfirmDeleteNote = async () => {
    if (!deleteTarget) return;
    const activeToken = getActiveToken();
    if (!activeToken) return;
    setDeletingNote(true);
    try {
      const res = await apiFetch(`/study-materials/${deleteTarget.id}`, {
        method: "DELETE",
        token: activeToken,
      });
      if (res.ok) {
        setDeleteTarget(null);
        await Promise.all([fetchCategories(), fetchMaterials()]);
      }
    } catch {
    } finally {
      setDeletingNote(false);
    }
  };

  const openRechargeModal = () => {
    setUnlockTarget(null);
    window.dispatchEvent(new CustomEvent("open-credit-recharge"));
  };

  return (
    <div className="space-y-4 pb-20 sm:pb-12 animate-in fade-in duration-200 max-w-full">
      {/* ═══════ COMPACT RETURN BAR TO DASHBOARD (Standalone Route Only) ═══════ */}
      {!embedded && (
        <div className="flex items-center justify-between gap-3 pt-1">
          <button
            type="button"
            onClick={() => {
              router.push(role === "teacher" ? "/dashboard/teacher" : "/dashboard/student");
            }}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white dark:bg-[#111C31] border border-slate-200/90 dark:border-slate-800 text-xs font-bold text-slate-700 dark:text-slate-200 hover:text-blue-600 dark:hover:text-blue-400 hover:border-blue-300 dark:hover:border-blue-700 shadow-2xs transition-all cursor-pointer group active:scale-95 shrink-0"
            title="Return to Dashboard"
          >
            <ArrowLeft className="w-4 h-4 transition-transform group-hover:-translate-x-0.5 text-slate-500 dark:text-slate-400 group-hover:text-blue-600 dark:group-hover:text-blue-400" />
            <span>Back</span>
          </button>
          <span className="text-[11px] sm:text-xs font-semibold text-slate-500 dark:text-slate-400 truncate text-right">
            Placement Study Materials &amp; Notes
          </span>
        </div>
      )}

      {/* ═══════ HEADER BANNER ═══════ */}
      <div className="relative overflow-hidden rounded-2xl sm:rounded-3xl bg-gradient-to-r from-[#1E1B4B] via-[#2E1065] to-[#0F172A] border border-purple-500/25 p-4 sm:p-7 text-white shadow-xl">
        <div className="absolute top-0 right-0 -mr-10 -mt-10 w-48 h-48 bg-purple-500/15 rounded-full blur-2xl pointer-events-none" />
        <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div className="space-y-2 max-w-2xl min-w-0">
            <div className="flex flex-wrap items-center gap-1.5 sm:gap-2">
              <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10px] sm:text-[10.5px] font-black uppercase tracking-wider bg-purple-500/20 text-purple-300 border border-purple-400/30 whitespace-nowrap">
                <Sparkles className="w-3 h-3 fill-purple-300 shrink-0" /> Premium Study Resources
              </span>
              <span className="text-[11px] text-purple-300/85 font-medium whitespace-nowrap">
                Verified Placement Kits
              </span>
            </div>
            <h1 className="text-xl sm:text-2xl md:text-3xl font-extrabold tracking-tight text-white leading-snug">
              Testora Quiz Learning Hub — Study Notes
            </h1>
            <p className="text-xs sm:text-sm text-purple-200/80 leading-relaxed">
              Curated placement preparation kits, aptitude &amp; reasoning handbooks, coding guides, JEE/NEET/GATE/CAT/UPSC notes in downloadable PDF and editable Word (.docx) formats.
            </p>
            <div className="flex flex-wrap items-center gap-2 pt-1">
              <a href="/dashboard/student?tab=mock-tests" className="px-2.5 py-1 rounded-xl bg-white/10 hover:bg-white/20 border border-white/15 text-[11px] font-bold text-white transition-colors whitespace-nowrap">
                50+ Mock Tests
              </a>
              <span className="px-2.5 py-1 rounded-xl bg-emerald-500/20 border border-emerald-400/30 text-[11px] font-bold text-emerald-200 whitespace-nowrap">
                {libraryTotalNotes > 0 ? libraryTotalNotes : totalNotes > 0 ? totalNotes : "110+"} Study Notes (PDF &amp; Word)
              </span>
              <a href="/dashboard/student?tab=question-bank" className="px-2.5 py-1 rounded-xl bg-indigo-500/20 hover:bg-indigo-500/30 border border-indigo-400/30 text-[11px] font-bold text-indigo-200 transition-colors whitespace-nowrap">
                50 Sets · 2,500+ Question Bank Qs
              </a>
            </div>
          </div>

          {/* Right Actions: Upload Notes (Teachers/Admins) + Wallet Balance */}
          <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 shrink-0">
            {canAuthorNotes && (
              <button
                type="button"
                onClick={() => {
                  setUploadError(null);
                  setShowUploadModal(true);
                }}
                className="px-4 py-2.5 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-black flex items-center justify-center gap-1.5 shadow-md cursor-pointer active:scale-95 transition-all whitespace-nowrap"
              >
                <Plus className="w-4 h-4 stroke-[2.5]" />
                <span>Upload Study Note</span>
              </button>
            )}
            <div className="p-3 sm:p-3.5 rounded-2xl bg-white/10 backdrop-blur-md border border-white/15 flex items-center justify-between gap-3 w-full sm:w-auto">
              <div className="flex items-center gap-3 min-w-0">
                <div className="w-10 h-10 rounded-xl bg-amber-400 text-slate-950 flex items-center justify-center font-black shadow-xs shrink-0">
                  <Coins className="w-5 h-5 fill-slate-950" />
                </div>
                <div className="min-w-0">
                  <span className="text-[10px] uppercase font-bold text-purple-200 tracking-wider block truncate">
                    Your Wallet Balance
                  </span>
                  <div className="text-base sm:text-lg font-black text-amber-300 leading-tight truncate">
                    {userBalance !== null ? `${userBalance.toLocaleString()} Credits` : "Loading..."}
                  </div>
                </div>
              </div>
              <button
                type="button"
                onClick={openRechargeModal}
                className="px-3 py-1.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 text-xs font-bold transition-all shadow-xs cursor-pointer active:scale-95 shrink-0 whitespace-nowrap"
              >
                + Recharge
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* ═══════ SEARCH & CATEGORY FILTER BAR ═══════ */}
      <div className="space-y-3">
        {/* Category Pills */}
        <div className="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar py-1 px-0.5 max-w-full touch-pan-x">
          {categoriesList.map((tab) => {
            const isSelected = selectedCategory === tab.slug;
            const getIcon = () => {
              if (tab.slug === "quantitative_aptitude" || tab.icon === "Calculator") return <Calculator className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-blue-500"}`} />;
              if (tab.slug === "logical_reasoning" || tab.icon === "Brain") return <Brain className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-purple-500"}`} />;
              if (tab.slug === "programming_fundamentals" || tab.icon === "Terminal") return <Terminal className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-blue-500"}`} />;
              if (tab.slug === "technical_subjects" || tab.icon === "Cpu") return <Cpu className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-indigo-500"}`} />;
              if (tab.slug === "placement_preparation" || tab.icon === "Briefcase") return <Briefcase className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-amber-500"}`} />;
              if (tab.slug === "company_notes" || tab.icon === "Building2") return <Building2 className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-purple-500"}`} />;
              if (tab.slug === "dsa" || tab.icon === "Code2") return <Code2 className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-amber-500"}`} />;
              if (tab.slug === "web_development" || tab.icon === "Monitor") return <Monitor className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-blue-500"}`} />;
              if (tab.slug === "cloud_computing" || tab.icon === "Cloud") return <Cloud className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-indigo-500"}`} />;
              if (tab.slug === "all" || tab.icon === "FolderOpen") return <FolderOpen className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-emerald-500"}`} />;
              return <BookOpen className={`w-3.5 h-3.5 ${isSelected ? "text-white" : "text-purple-500"}`} />;
            };

            return (
              <button
                key={tab.slug}
                type="button"
                onClick={() => handleCategorySelect(tab.slug)}
                className={`flex items-center gap-2 px-3 sm:px-3.5 py-2 rounded-xl text-xs font-semibold whitespace-nowrap shrink-0 transition-all cursor-pointer ${
                  isSelected
                    ? "bg-purple-600 text-white shadow-sm shadow-purple-600/25"
                    : "bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white hover:bg-slate-50 dark:hover:bg-slate-800"
                }`}
              >
                {getIcon()}
                <span>{tab.name}</span>
                {tab.badge && (
                  <span className={`px-1.5 py-0.2 rounded text-[9px] font-extrabold uppercase ${
                    isSelected
                      ? "bg-white/20 text-white"
                      : tab.badge === "NEW" || tab.badge_color === "purple"
                      ? "bg-purple-100 text-purple-700 dark:bg-purple-950 dark:text-purple-300"
                      : tab.badge === "FREE" || tab.badge_color === "green"
                      ? "bg-emerald-100 text-emerald-700 dark:bg-emerald-950 dark:text-emerald-300"
                      : "bg-amber-100 text-amber-700 dark:bg-amber-950 dark:text-amber-300"
                  }`}>
                    {tab.badge}
                  </span>
                )}
                {tab.count !== undefined && tab.count > 0 && (
                  <span className={`text-[10px] opacity-75 font-mono ${isSelected ? "text-purple-100" : "text-slate-400"}`}>
                    ({tab.count})
                  </span>
                )}
              </button>
            );
          })}
        </div>

        {/* Search & Free/Paid Filter Controls */}
        <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 justify-between">
          <div className="relative w-full sm:max-w-md">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search by company, topic, or title..."
              className="w-full pl-9 pr-4 py-2 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 text-xs text-slate-900 dark:text-white placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-purple-500"
            />
            {searchQuery && (
              <button
                onClick={() => setSearchQuery("")}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>

          <div className="grid grid-cols-2 sm:flex items-center gap-1 bg-slate-100 dark:bg-slate-800/80 p-1 rounded-xl shrink-0 w-full sm:w-auto">
            <button
              type="button"
              onClick={() => setPaidFilter("all")}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors cursor-pointer flex items-center justify-center whitespace-nowrap ${
                paidFilter === "all"
                  ? "bg-white dark:bg-slate-900 text-slate-900 dark:text-white shadow-2xs"
                  : "text-slate-500 dark:text-slate-400 hover:text-slate-900"
              }`}
            >
              All Notes
            </button>
            <button
              type="button"
              onClick={() => setPaidFilter("free")}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors cursor-pointer flex items-center justify-center whitespace-nowrap ${
                paidFilter === "free"
                  ? "bg-emerald-600 text-white shadow-2xs"
                  : "text-slate-500 dark:text-slate-400 hover:text-slate-900"
              }`}
            >
              100% Free
            </button>
            <button
              type="button"
              onClick={() => setPaidFilter("paid")}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors cursor-pointer flex items-center justify-center whitespace-nowrap ${
                paidFilter === "paid"
                  ? "bg-purple-600 text-white shadow-2xs"
                  : "text-slate-500 dark:text-slate-400 hover:text-slate-900"
              }`}
            >
              💎 Credit Unlock
            </button>
            <button
              type="button"
              onClick={() => setBookmarkedOnly(!bookmarkedOnly)}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-colors cursor-pointer flex items-center justify-center gap-1 whitespace-nowrap ${
                bookmarkedOnly
                  ? "bg-amber-500 text-white shadow-2xs"
                  : "text-slate-500 dark:text-slate-400 hover:text-slate-900"
              }`}
            >
              <Bookmark className="w-3 h-3" /> Saved
            </button>
          </div>
        </div>
      </div>

      {/* ═══════ STUDY MATERIALS GRID ═══════ */}
      {loading ? (
        <div className="py-20 flex flex-col items-center justify-center text-slate-400">
          <Loader2 className="w-8 h-8 animate-spin text-purple-600 mb-2" />
          <p className="text-xs">Loading verified study materials...</p>
        </div>
      ) : materials.length === 0 ? (
        <div className="py-16 text-center rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-8 space-y-3">
          <div className="w-12 h-12 rounded-2xl bg-purple-50 dark:bg-purple-950/50 text-purple-600 mx-auto flex items-center justify-center">
            <BookOpen className="w-6 h-6" />
          </div>
          <h3 className="text-base font-bold text-slate-800 dark:text-slate-200">
            No study materials found
          </h3>
          <p className="text-xs text-slate-500 max-w-sm mx-auto">
            Try adjusting your search query or switching to another category.
          </p>
          <button
            type="button"
            onClick={() => {
              setSelectedCategory("all");
              setPaidFilter("all");
              setSearchQuery("");
            }}
            className="px-4 py-2 rounded-xl bg-purple-600 text-white text-xs font-bold shadow-xs hover:bg-purple-700 transition-colors"
          >
            Reset Filters
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-5">
          {materials.map((mat) => {
            const isAccessible = mat.is_unlocked || !mat.is_paid;

            return (
              <div
                key={mat.id}
                className="group relative flex flex-col justify-between rounded-2xl bg-white dark:bg-slate-900 border border-slate-200/90 dark:border-slate-800 shadow-xs hover:shadow-lg hover:border-purple-300 dark:hover:border-purple-800/80 transition-all duration-200"
              >
                {/* Top Accent Strip */}
                <div
                  className={`h-1.5 w-full rounded-t-2xl ${
                    mat.is_paid ? "bg-gradient-to-r from-purple-600 to-indigo-600" : "bg-gradient-to-r from-emerald-500 to-teal-500"
                  }`}
                />

                <div className="p-4 sm:p-5 flex-1 flex flex-col justify-between space-y-3">
                  {/* Category & Badge Header */}
                  <div>
                    <div className="flex items-center justify-between gap-2 mb-2">
                      <span className="text-[10px] font-bold uppercase tracking-wider text-purple-600 dark:text-purple-400 bg-purple-50 dark:bg-purple-950/60 px-2 py-0.5 rounded-md truncate">
                        {mat.category_display}
                      </span>
                      {mat.is_paid ? (
                        <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold uppercase bg-amber-400/20 text-amber-700 dark:text-amber-300 border border-amber-300/40 shrink-0 flex items-center gap-1">
                          <Coins className="w-3 h-3 fill-amber-500 text-amber-500" />
                          {mat.credit_cost} Credits
                        </span>
                      ) : (
                        <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold uppercase bg-emerald-50 text-emerald-700 dark:bg-emerald-950/80 dark:text-emerald-300 border border-emerald-200/80 shrink-0">
                          100% Free
                        </span>
                      )}
                    </div>

                    <h3 className="text-sm sm:text-base font-bold text-slate-900 dark:text-white group-hover:text-purple-600 dark:group-hover:text-purple-400 transition-colors leading-snug line-clamp-2">
                      {mat.title}
                    </h3>

                    {mat.description && (
                      <p className="text-xs text-slate-500 dark:text-slate-400 mt-1.5 line-clamp-2 leading-relaxed">
                        {mat.description}
                      </p>
                    )}
                  </div>

                  {/* Metadata Chips */}
                  <div className="pt-2 border-t border-slate-100 dark:border-slate-800/80 space-y-1 text-[11px] text-slate-400">
                    {(mat.exam_name || mat.difficulty) && (
                      <div className="flex items-center justify-between gap-2 text-[10px] text-slate-500 dark:text-slate-400">
                        <span className="truncate font-semibold">{mat.exam_name || mat.company_name || mat.subject}</span>
                        {mat.difficulty && <span className="px-1.5 py-0.2 rounded bg-slate-100 dark:bg-slate-800 font-bold shrink-0">{mat.difficulty}</span>}
                      </div>
                    )}
                    <div className="flex items-center justify-between">
                      <span className="flex items-center gap-1">
                        <FileText className="w-3.5 h-3.5" />
                        PDF{mat.docx_url ? " & Word" : ""} • {mat.pages_count || 5} Pages • {mat.file_size_mb || 0.05} MB
                      </span>
                      <span>
                        {mat.downloads_count.toLocaleString()} downloads
                      </span>
                    </div>
                  </div>
                </div>

                {/* Footer Action Button */}
                <div className="p-3 sm:px-4 sm:pb-4 pt-0 space-y-2">
                  {isAccessible ? (
                    <div className="flex flex-wrap items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => setPreviewTarget(mat)}
                        className="flex-1 py-2 px-3 rounded-xl bg-purple-50 dark:bg-purple-950/60 hover:bg-purple-100 dark:hover:bg-purple-900/60 text-purple-700 dark:text-purple-300 text-xs font-bold transition-all flex items-center justify-center gap-1.5 cursor-pointer"
                      >
                        <Eye className="w-3.5 h-3.5" />
                        <span>Read Online</span>
                      </button>
                      <div className="relative" onClick={(e) => e.stopPropagation()}>
                        <button
                          type="button"
                          onClick={() => {
                            if (!mat.docx_url) {
                              handleDownload(mat, "pdf");
                              return;
                            }
                            setOpenDownloadId(openDownloadId === mat.id ? null : mat.id);
                          }}
                          className="py-2 px-3 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-all shadow-xs flex items-center justify-center gap-1.5 cursor-pointer"
                          title="Download Study Material"
                          aria-expanded={openDownloadId === mat.id}
                        >
                          <Download className="w-3.5 h-3.5" />
                          <span>Download</span>
                          {mat.docx_url && <ChevronRight className={`w-3 h-3 transition-transform ${openDownloadId === mat.id ? "rotate-90" : ""}`} />}
                        </button>
                        {openDownloadId === mat.id && (
                          <div className="absolute right-0 bottom-full mb-2 w-52 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 shadow-2xl p-1.5 z-30 space-y-1">
                            <div className="px-2.5 py-1 text-[10px] font-bold uppercase tracking-wider text-slate-400">
                              Select Format
                            </div>
                            <button
                              type="button"
                              onClick={() => {
                                setOpenDownloadId(null);
                                handleDownload(mat, "pdf");
                              }}
                              className="w-full flex items-center justify-between px-2.5 py-2 rounded-xl hover:bg-emerald-50 dark:hover:bg-emerald-950/50 text-left text-xs font-bold text-slate-800 dark:text-slate-100 cursor-pointer"
                            >
                              <span className="flex items-center gap-2">
                                <Download className="w-3.5 h-3.5 text-emerald-600" />
                                <span>PDF Document</span>
                              </span>
                              <span className="text-[10px] text-slate-400 font-medium">{mat.pages_count || 14}p</span>
                            </button>
                            {mat.docx_url && (
                              <button
                                type="button"
                                onClick={() => {
                                  setOpenDownloadId(null);
                                  handleDownload(mat, "docx");
                                }}
                                className="w-full flex items-center justify-between px-2.5 py-2 rounded-xl hover:bg-blue-50 dark:hover:bg-blue-950/50 text-left text-xs font-bold text-slate-800 dark:text-slate-100 cursor-pointer"
                              >
                                <span className="flex items-center gap-2">
                                  <FileText className="w-3.5 h-3.5 text-blue-600" />
                                  <span>Word Document (.docx)</span>
                                </span>
                                <span className="text-[10px] text-slate-400 font-medium">.docx</span>
                              </button>
                            )}
                          </div>
                        )}
                      </div>
                      <button
                        type="button"
                        onClick={() => handleToggleBookmark(mat)}
                        className={`py-2 px-2 rounded-xl border text-xs transition-all cursor-pointer ${
                          mat.is_bookmarked
                            ? "border-amber-300 bg-amber-50 text-amber-600"
                            : "border-slate-200 dark:border-slate-700 text-slate-400 hover:text-amber-500"
                        }`}
                        title="Save / Bookmark Note"
                      >
                        <Bookmark className={`w-3.5 h-3.5 ${mat.is_bookmarked ? "fill-current" : ""}`} />
                      </button>
                      {canAuthorNotes && (
                        <button
                          type="button"
                          onClick={() => setShareNoteTarget(mat)}
                          className="py-2 px-2 rounded-xl border border-indigo-200 dark:border-indigo-800 bg-indigo-50/70 dark:bg-indigo-950/50 text-indigo-700 dark:text-indigo-300 text-xs transition-all cursor-pointer"
                          title="Share to Classroom"
                        >
                          <Share2 className="w-3.5 h-3.5" />
                        </button>
                      )}
                      {mat.can_manage && (
                        <button
                          type="button"
                          onClick={() => setDeleteTarget(mat)}
                          className="py-2 px-2 rounded-xl bg-rose-50 hover:bg-rose-100 dark:bg-rose-950/50 dark:hover:bg-rose-900/60 text-rose-600 dark:text-rose-400 text-xs font-bold transition-all flex items-center justify-center cursor-pointer"
                          title="Delete Your Note"
                          aria-label={`Delete ${mat.title}`}
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      )}
                    </div>
                  ) : (
                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => {
                          setUnlockTarget(mat);
                          setUnlockError(null);
                        }}
                        className="flex-1 py-2 px-3 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white text-xs font-bold transition-all shadow-md shadow-purple-600/20 flex items-center justify-center gap-1.5 cursor-pointer active:scale-95"
                      >
                        <Lock className="w-3.5 h-3.5" />
                        <span>Unlock with {mat.credit_cost} Credits</span>
                      </button>
                      {canAuthorNotes && (
                        <button
                          type="button"
                          onClick={() => setShareNoteTarget(mat)}
                          className="py-2 px-2.5 rounded-xl border border-indigo-200 bg-indigo-50 text-indigo-700 text-xs cursor-pointer"
                          title="Share to Classroom"
                        >
                          <Share2 className="w-3.5 h-3.5" />
                        </button>
                      )}
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* ═══════ PAGINATION BAR ═══════ */}
      {totalPages > 1 && (
        <div className="flex items-center justify-between pt-2 px-1 text-xs">
          <span className="text-slate-500 font-medium">
            Showing page {page} of {totalPages} ({totalNotes} total study notes)
          </span>
          <div className="flex items-center gap-2">
            <button
              type="button"
              disabled={page <= 1}
              onClick={() => setPage((p) => Math.max(1, p - 1))}
              className="px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 flex items-center gap-1 cursor-pointer"
            >
              <ChevronLeft className="w-3.5 h-3.5" /> Prev
            </button>
            <button
              type="button"
              disabled={page >= totalPages}
              onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
              className="px-3 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 flex items-center gap-1 cursor-pointer"
            >
              Next <ChevronRight className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      )}

      <ShareToClassroomModal
        open={Boolean(shareNoteTarget)}
        onClose={() => setShareNoteTarget(null)}
        resourceType="study_material"
        resourceId={shareNoteTarget?.id || ""}
        resourceTitle={shareNoteTarget?.title || ""}
      />

      {/* ═══════ UNLOCK CONFIRMATION MODAL ═══════ */}
      {unlockTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs animate-in fade-in duration-200">
          <div className="w-full max-w-sm rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-6 space-y-4 shadow-2xl animate-in zoom-in-95 duration-200">
            <div className="flex items-center justify-between pb-2 border-b border-slate-100 dark:border-slate-800">
              <div className="flex items-center gap-2 text-slate-900 dark:text-white font-bold text-sm">
                <Coins className="w-4 h-4 text-amber-500 fill-amber-500" />
                <span>Unlock Premium Notes</span>
              </div>
              <button
                type="button"
                onClick={() => setUnlockTarget(null)}
                className="text-slate-400 hover:text-slate-600 dark:hover:text-white cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="space-y-2">
              <h4 className="text-sm font-bold text-slate-900 dark:text-white leading-snug">
                {unlockTarget.title}
              </h4>
              <p className="text-xs text-slate-500 dark:text-slate-400">
                This study material will be permanently unlocked in your account.
              </p>
            </div>

            {/* Cost Breakdown Box */}
            <div className="p-3 rounded-xl bg-purple-50 dark:bg-purple-950/40 border border-purple-200/80 dark:border-purple-900/60 space-y-1.5 text-xs">
              <div className="flex items-center justify-between text-slate-600 dark:text-slate-300">
                <span>Unlock Fee:</span>
                <span className="font-bold text-purple-700 dark:text-purple-300">
                  {unlockTarget.credit_cost} Credits
                </span>
              </div>
              <div className="flex items-center justify-between text-slate-600 dark:text-slate-300">
                <span>Your Available Balance:</span>
                <span className="font-bold text-amber-600 dark:text-amber-400">
                  {userBalance ?? 0} Credits
                </span>
              </div>
            </div>

            {unlockError && (
              <div className="p-2.5 rounded-xl bg-rose-50 dark:bg-rose-950/50 border border-rose-200 dark:border-rose-900 text-[11px] text-rose-700 dark:text-rose-300 flex items-start gap-2">
                <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
                <span>{unlockError}</span>
              </div>
            )}

            {/* Modal Actions */}
            <div className="space-y-2 pt-1">
              {userBalance !== null && userBalance >= unlockTarget.credit_cost ? (
                <button
                  type="button"
                  disabled={unlocking}
                  onClick={handleConfirmUnlock}
                  className="w-full py-2.5 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-700 hover:to-indigo-700 text-white text-xs font-bold transition-all shadow-md flex items-center justify-center gap-1.5 cursor-pointer disabled:opacity-50"
                >
                  {unlocking ? (
                    <>
                      <Loader2 className="w-3.5 h-3.5 animate-spin" />
                      <span>Unlocking Notes...</span>
                    </>
                  ) : (
                    <>
                      <Unlock className="w-3.5 h-3.5" />
                      <span>Confirm &amp; Unlock ({unlockTarget.credit_cost} Credits)</span>
                    </>
                  )}
                </button>
              ) : (
                <div className="space-y-2">
                  <button
                    type="button"
                    onClick={openRechargeModal}
                    className="w-full py-2.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 text-xs font-bold transition-all shadow-md flex items-center justify-center gap-1.5 cursor-pointer"
                  >
                    <Coins className="w-3.5 h-3.5 fill-slate-950" />
                    <span>Recharge Wallet (+15k Plan)</span>
                  </button>
                  <p className="text-[10.5px] text-center text-slate-400">
                    You need {unlockTarget.credit_cost - (userBalance || 0)} more credits.
                  </p>
                </div>
              )}

              <button
                type="button"
                onClick={() => setUnlockTarget(null)}
                className="w-full py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 text-xs font-semibold hover:bg-slate-200 dark:hover:bg-slate-700 transition-colors cursor-pointer"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}

      {/* ═══════ PDF PREVIEW MODAL ═══════ */}
      {previewTarget && previewTarget.file_url && (
        <div 
          className="fixed inset-0 z-[100] flex flex-col justify-end sm:justify-center p-0 sm:p-4 md:p-6 bg-slate-950/85 backdrop-blur-sm animate-in fade-in duration-200"
          onClick={() => setPreviewTarget(null)}
        >
          <div 
            className="w-full max-w-5xl h-[90dvh] sm:h-[88vh] max-h-[90dvh] sm:max-h-[88vh] rounded-t-3xl sm:rounded-2xl bg-white dark:bg-[#111C31] border-t sm:border border-slate-200 dark:border-slate-800 shadow-2xl flex flex-col overflow-hidden animate-in slide-in-from-bottom-5 sm:zoom-in-95 duration-200"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Mobile Sheet Pull Indicator */}
            <div className="sm:hidden pt-2.5 pb-1 flex justify-center shrink-0 bg-slate-50 dark:bg-[#15233D] border-b border-slate-100 dark:border-slate-800/50">
              <div className="w-10 h-1 bg-slate-300 dark:bg-slate-700 rounded-full" />
            </div>

            {/* Header */}
            <div className="px-3.5 sm:px-5 py-2.5 sm:py-3 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between gap-2 bg-slate-50 dark:bg-[#15233D] shrink-0 z-20">
              <div className="flex items-center gap-2.5 min-w-0 flex-1">
                <div className="w-8 h-8 rounded-lg bg-purple-100 dark:bg-purple-950/60 text-purple-600 dark:text-purple-400 flex items-center justify-center shrink-0">
                  <FileText className="w-4 h-4" />
                </div>
                <div className="min-w-0 flex-1">
                  <h3 className="text-xs sm:text-sm font-bold text-slate-900 dark:text-white truncate" title={previewTarget.title}>
                    {previewTarget.title}
                  </h3>
                  <div className="flex items-center gap-1.5 mt-0.5">
                    <span className="text-[10.5px] text-slate-500 dark:text-slate-400 truncate">
                      {previewTarget.category_display || previewTarget.category || "Study Material"}
                    </span>
                    {previewTarget.pages_count ? (
                      <>
                        <span className="text-slate-300 dark:text-slate-600 text-[10px]">•</span>
                        <span className="text-[10px] text-slate-400">{previewTarget.pages_count} Pages</span>
                      </>
                    ) : null}
                  </div>
                </div>
              </div>

              {/* Header Right Actions */}
              <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
                {/* Online Reader vs Native PDF Switcher */}
                <div className="flex items-center bg-slate-200/70 dark:bg-slate-800 p-0.5 rounded-lg">
                  <button
                    type="button"
                    onClick={() => setPreviewMode("reader")}
                    className={`px-2 py-1 rounded-md text-[11px] font-bold transition-all cursor-pointer ${
                      previewMode === "reader"
                        ? "bg-white dark:bg-slate-900 text-purple-700 dark:text-purple-300 shadow-2xs"
                        : "text-slate-600 dark:text-slate-300"
                    }`}
                  >
                    Notes Reader
                  </button>
                  <button
                    type="button"
                    onClick={() => setPreviewMode("pdf")}
                    className={`px-2 py-1 rounded-md text-[11px] font-bold transition-all cursor-pointer ${
                      previewMode === "pdf"
                        ? "bg-white dark:bg-slate-900 text-purple-700 dark:text-purple-300 shadow-2xs"
                        : "text-slate-600 dark:text-slate-300"
                    }`}
                  >
                    PDF View
                  </button>
                </div>

                {/* Open in new tab / fullscreen for desktop */}
                <a
                  href={getFullDownloadUrl(previewTarget.file_url, previewTarget.id, false)}
                  target="_blank"
                  rel="noreferrer"
                  className="hidden md:inline-flex items-center gap-1 px-2.5 py-1.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 hover:bg-slate-100 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 text-xs font-semibold transition-colors"
                  title="Open in New Tab"
                >
                  <span>Open in Tab</span>
                  <ExternalLink className="w-3.5 h-3.5" />
                </a>

                {/* Download Button */}
                <button
                  type="button"
                  onClick={() => handleDownload(previewTarget)}
                  className="px-2.5 sm:px-3 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold transition-all shadow-xs flex items-center gap-1 cursor-pointer active:scale-95"
                >
                  <Download className="w-3.5 h-3.5" />
                  <span className="hidden xs:inline">Download</span>
                </button>

                {/* Close Button */}
                <button
                  type="button"
                  onClick={() => setPreviewTarget(null)}
                  className="h-8 w-8 sm:h-9 sm:w-9 rounded-xl bg-slate-200 hover:bg-slate-300 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 flex items-center justify-center transition-all cursor-pointer shadow-xs active:scale-95"
                  title="Close Preview (Esc)"
                  aria-label="Close Preview"
                >
                  <X className="w-4 h-4 sm:w-5 sm:h-5 stroke-[2.5]" />
                </button>
              </div>
            </div>

            {/* Online Reader OR Embedded PDF Preview */}
            <div className="flex-1 w-full bg-slate-100 dark:bg-slate-950 flex flex-col min-h-0 relative overflow-auto -webkit-overflow-scrolling-touch">
              {previewMode === "reader" ? (
                <div className="max-w-3xl w-full mx-auto p-4 sm:p-6 space-y-4">
                  {loadingReader ? (
                    <div className="py-16 flex flex-col items-center justify-center text-slate-400">
                      <Loader2 className="w-7 h-7 animate-spin text-purple-600 mb-2" />
                      <p className="text-xs">Loading study material pages...</p>
                    </div>
                  ) : readerPages.length > 0 ? (
                    readerPages.map((pg) => (
                      <div
                        key={pg.page}
                        className="rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 p-4 sm:p-6 shadow-xs space-y-2"
                      >
                        <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-2">
                          <span className="text-[11px] font-bold uppercase tracking-wider text-purple-600 dark:text-purple-400">
                            Page {pg.page}
                          </span>
                          <span className="text-[10px] text-slate-400">{previewTarget.category_display}</span>
                        </div>
                        <pre className="whitespace-pre-wrap font-sans text-xs sm:text-[13px] leading-relaxed text-slate-700 dark:text-slate-200">
                          {pg.text}
                        </pre>
                      </div>
                    ))
                  ) : (
                    <div className="rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 p-6 text-center space-y-3">
                      <p className="text-xs text-slate-500">
                        Switch to <strong>PDF View</strong> or click <strong>Download</strong> to inspect this document.
                      </p>
                      <button
                        type="button"
                        onClick={() => setPreviewMode("pdf")}
                        className="px-4 py-2 rounded-xl bg-purple-600 text-white text-xs font-bold cursor-pointer"
                      >
                        Open PDF View
                      </button>
                    </div>
                  )}
                </div>
              ) : (
                <iframe
                  src={getPreviewUrl(previewTarget)}
                  className="w-full h-full border-0 flex-1 min-h-[300px]"
                  title={previewTarget.title}
                  allow="autoplay"
                />
              )}
              {previewTarget.file_url && previewTarget.file_url.includes("drive.google.com") && (
                <div className="p-2 text-center bg-slate-50 dark:bg-[#15233D] border-t border-slate-200 dark:border-slate-800 shrink-0">
                  <a
                    href={previewTarget.file_url}
                    target="_blank"
                    rel="noreferrer"
                    className="text-xs font-bold text-purple-600 hover:text-purple-700 underline inline-flex items-center gap-1"
                  >
                    <span>Having trouble previewing? Open document in Google Drive</span>
                    <ExternalLink className="w-3 h-3" />
                  </a>
                </div>
              )}
            </div>

            {/* Mobile Bottom Quick Actions Bar */}
            <div className="sm:hidden px-3 py-2 border-t border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-[#15233D] flex items-center justify-between gap-2 shrink-0">
              <a
                href={getFullDownloadUrl(previewTarget.file_url, previewTarget.id, false)}
                target="_blank"
                rel="noreferrer"
                className="flex-1 py-2 px-2.5 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-200 text-xs font-bold flex items-center justify-center gap-1.5 shadow-2xs text-center active:scale-95 transition-all"
              >
                <ExternalLink className="w-3.5 h-3.5 text-blue-600" />
                <span>Open PDF</span>
              </a>
              <button
                type="button"
                onClick={() => handleDownload(previewTarget)}
                className="flex-1 py-2 px-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold flex items-center justify-center gap-1.5 shadow-xs cursor-pointer active:scale-95 transition-all"
              >
                <Download className="w-3.5 h-3.5" />
                <span>Download</span>
              </button>
              <button
                type="button"
                onClick={() => setPreviewTarget(null)}
                className="py-2 px-3 rounded-xl bg-slate-200 hover:bg-slate-300 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-800 dark:text-slate-200 text-xs font-bold flex items-center justify-center gap-1 shadow-xs cursor-pointer active:scale-95 transition-all"
              >
                <X className="w-3.5 h-3.5 stroke-[2.5]" />
                <span>Close</span>
              </button>
            </div>
          </div>
        </div>
      )}

      {/* ═══════ TEACHER / ADMIN UPLOAD STUDY NOTE MODAL ═══════ */}
      {showUploadModal && canAuthorNotes && (
        <div
          className="fixed inset-0 z-[105] bg-slate-950/75 backdrop-blur-xs flex items-center justify-center p-4"
          onClick={() => !savingNote && setShowUploadModal(false)}
        >
          <div
            role="dialog"
            aria-modal="true"
            className="w-full max-w-lg rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 sm:p-6 shadow-2xl space-y-4 max-h-[92vh] overflow-y-auto"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
              <div className="flex items-center gap-2 font-bold text-sm text-slate-900 dark:text-white">
                <Upload className="w-4 h-4 text-emerald-600" />
                <span>Upload Study Note / PDF Material</span>
              </div>
              <button
                type="button"
                onClick={() => setShowUploadModal(false)}
                className="text-slate-400 hover:text-slate-600 dark:hover:text-white cursor-pointer"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <form onSubmit={handleCreateNote} className="space-y-3.5 text-xs">
              <div>
                <label className="block font-bold text-slate-700 dark:text-slate-200 mb-1">
                  Upload File (.pdf, .docx, .txt, .md — Max 25MB)
                </label>
                <input
                  type="file"
                  accept=".pdf,.docx,.txt,.md"
                  onChange={(e) => {
                    const f = e.target.files?.[0];
                    if (f) handleFileUpload(f);
                  }}
                  className="w-full text-xs file:mr-3 file:py-2 file:px-3 file:rounded-xl file:border-0 file:bg-purple-50 file:text-purple-700 file:font-bold hover:file:bg-purple-100 dark:file:bg-purple-950 dark:file:text-purple-300 border border-slate-200 dark:border-slate-700 rounded-xl p-1.5"
                />
                {uploadingFile && (
                  <p className="text-[11px] text-purple-600 mt-1 flex items-center gap-1">
                    <Loader2 className="w-3 h-3 animate-spin" /> Uploading file to persistent storage...
                  </p>
                )}
                {newFileUrl && !uploadingFile && (
                  <p className="text-[11px] text-emerald-600 dark:text-emerald-400 mt-1 font-semibold">
                    File attached ({newFileType.toUpperCase()}, {newFileSizeMb} MB, {newPagesCount} pages)
                  </p>
                )}
              </div>

              <div>
                <label className="block font-bold text-slate-700 dark:text-slate-200 mb-1">Note Title</label>
                <input
                  type="text"
                  required
                  value={newTitle}
                  onChange={(e) => setNewTitle(e.target.value)}
                  placeholder="e.g. Time, Speed & Distance Formulas + Solved PYQs"
                  className="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                />
              </div>

              <div>
                <label className="block font-bold text-slate-700 dark:text-slate-200 mb-1">Category</label>
                <select
                  value={newCategory}
                  onChange={(e) => setNewCategory(e.target.value)}
                  className="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                >
                  {CATEGORY_TABS.filter((c) => c.slug !== "all").map((c) => (
                    <option key={c.slug} value={c.slug}>
                      {c.name}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block font-bold text-slate-700 dark:text-slate-200 mb-1">Description</label>
                <textarea
                  rows={2}
                  value={newDesc}
                  onChange={(e) => setNewDesc(e.target.value)}
                  placeholder="Key topics covered, solved examples, or target exam notes..."
                  className="w-full px-3 py-2 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                />
              </div>

              <div className="flex items-center gap-4 pt-1">
                <label className="flex items-center gap-2 font-semibold text-slate-700 dark:text-slate-200 cursor-pointer">
                  <input
                    type="checkbox"
                    checked={newIsPaid}
                    onChange={(e) => setNewIsPaid(e.target.checked)}
                    className="rounded border-slate-300"
                  />
                  <span>Require Credits to Unlock</span>
                </label>
                {newIsPaid && (
                  <input
                    type="number"
                    min={1}
                    max={999}
                    value={newCreditCost}
                    onChange={(e) => setNewCreditCost(Number(e.target.value))}
                    placeholder="Credits"
                    className="w-24 px-2.5 py-1.5 rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white"
                  />
                )}
              </div>

              {uploadError && (
                <div className="p-2.5 rounded-xl bg-rose-50 dark:bg-rose-950/50 border border-rose-200 dark:border-rose-900 text-rose-700 dark:text-rose-300 flex items-center gap-2">
                  <AlertCircle className="w-4 h-4 shrink-0" />
                  <span>{uploadError}</span>
                </div>
              )}

              <div className="flex items-center justify-end gap-2 pt-2">
                <button
                  type="button"
                  onClick={() => setShowUploadModal(false)}
                  className="px-4 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 font-semibold cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={savingNote || uploadingFile || !newFileUrl}
                  className="px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white font-bold shadow-xs cursor-pointer disabled:opacity-50"
                >
                  {savingNote ? "Publishing..." : "Publish Study Note"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* ═══════ DELETE STUDY NOTE CONFIRMATION MODAL ═══════ */}
      {deleteTarget && (
        <div
          className="fixed inset-0 z-[105] bg-slate-950/75 backdrop-blur-xs flex items-center justify-center p-4"
          onClick={() => !deletingNote && setDeleteTarget(null)}
        >
          <div
            className="w-full max-w-sm rounded-3xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-6 shadow-2xl space-y-4"
            onClick={(e) => e.stopPropagation()}
          >
            <h3 className="text-sm font-bold text-slate-900 dark:text-white">Delete Study Note?</h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Remove <strong>{deleteTarget.title}</strong> from the Study Materials library?
            </p>
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => setDeleteTarget(null)}
                className="flex-1 py-2 rounded-xl bg-slate-100 dark:bg-slate-800 text-xs font-semibold text-slate-600 dark:text-slate-300 cursor-pointer"
              >
                Cancel
              </button>
              <button
                type="button"
                disabled={deletingNote}
                onClick={handleConfirmDeleteNote}
                className="flex-1 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-bold cursor-pointer disabled:opacity-50"
              >
                {deletingNote ? "Deleting..." : "Yes, Delete"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

