"use client";

import React, { useEffect, useMemo, useState } from "react";
import {
  ArrowLeft,
  BookOpen,
  Building2,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Database,
  Download,
  Eye,
  FileText,
  HelpCircle,
  KeyRound,
  Layers,
  Loader2,
  RotateCcw,
  Search,
  Share2,
  Sparkles,
  X,
  XCircle,
} from "lucide-react";
import { apiFetch, getApiBase } from "@/lib/api";
import { useAuthStore } from "@/store/authStore";
import MathText from "@/components/MathText";
import { ShareToClassroomModal } from "../../classrooms/_components/ShareToClassroomModal";

interface QuestionBankSetSummary {
  id: string;
  slug: string;
  title: string;
  description?: string | null;
  category: string;
  category_display: string;
  subcategory?: string | null;
  exam_name?: string | null;
  company_name?: string | null;
  subject?: string | null;
  topic?: string | null;
  difficulty: string;
  total_questions: number;
  pages_count: number;
  pdf_url: string;
  docx_url: string;
  pdf_size_mb: number;
  docx_size_mb: number;
}

interface PracticeQuestionItem {
  id: string;
  number?: number;
  category?: string;
  company_name?: string | null;
  topic?: string;
  difficulty: string;
  question_type: string;
  question_text: string;
  options_json?: string | null;
}

interface CheckedResult {
  is_correct: boolean;
  correct_answer: string;
  explanation: string;
}

export default function QuestionBankPractice() {
  const { token, role } = useAuthStore();
  const activeToken =
    token || (typeof window !== "undefined" ? localStorage.getItem("token") || localStorage.getItem("access_token") : null);
  const canShareToClassroom = role === "teacher" || role === "super_admin" || role === "inst_admin" || role === "admin";

  const [viewMode, setViewMode] = useState<"sets" | "drill">("sets");

  // Mode 1: 50 Question Bank Sets State
  const [setsList, setSetsList] = useState<QuestionBankSetSummary[]>([]);
  const [qbCategories, setQbCategories] = useState<{ slug: string; name: string }[]>([]);
  const [selectedSetCat, setSelectedSetCat] = useState("all");
  const [selectedSetDiff, setSelectedSetDiff] = useState("all");
  const [setSearch, setSetSearch] = useState("");
  const [setPage, setSetPage] = useState(1);
  const [setTotal, setSetTotal] = useState(0);
  const [setTotalPages, setSetTotalPages] = useState(1);
  const [loadingSets, setLoadingSets] = useState(true);

  // Active Opened Set Practice View (No inline answer exposure!)
  const [openedSet, setOpenedSet] = useState<QuestionBankSetSummary | null>(null);
  const [setQuestions, setSetQuestions] = useState<PracticeQuestionItem[]>([]);
  const [loadingOpenedSet, setLoadingOpenedSet] = useState(false);

  // Separate Answer Key & Solutions Modal State
  const [keyModalSet, setKeyModalSet] = useState<QuestionBankSetSummary | null>(null);
  const [keyData, setKeyData] = useState<{ answer_key: any[]; solutions: any[] } | null>(null);
  const [loadingKeys, setLoadingKeys] = useState(false);
  const [keyTab, setKeyTab] = useState<"key" | "solutions">("key");

  // Share & Download Dropdown State
  const [shareSetTarget, setShareSetTarget] = useState<QuestionBankSetSummary | null>(null);
  const [openSetDownloadId, setOpenSetDownloadId] = useState<string | null>(null);

  // Mode 2: Individual Topic Drill State (paginated)
  const [items, setItems] = useState<PracticeQuestionItem[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [companies, setCompanies] = useState<string[]>([]);
  const [loadingDrill, setLoadingDrill] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState("all");
  const [selectedCompany, setSelectedCompany] = useState("all");
  const [selectedDifficulty, setSelectedDifficulty] = useState("all");
  const [searchQuery, setSearchQuery] = useState("");
  const [drillPage, setDrillPage] = useState(0);
  const [drillTotal, setDrillTotal] = useState(0);

  // Shared Interactive Answer State (per question, hidden until explicit Check!)
  const [selectedOptions, setSelectedOptions] = useState<Record<string, string>>({});
  const [checkingId, setCheckingId] = useState<string | null>(null);
  const [checkedResults, setCheckedResults] = useState<Record<string, CheckedResult>>({});
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const fetchSets = async () => {
    setLoadingSets(true);
    setErrorMsg(null);
    try {
      const p = new URLSearchParams({ page: String(setPage), limit: "18" });
      if (selectedSetCat !== "all") p.set("category", selectedSetCat);
      if (selectedSetDiff !== "all") p.set("difficulty", selectedSetDiff);
      if (setSearch.trim()) p.set("search", setSearch.trim());
      const res = await apiFetch(`/kb/question-bank-sets?${p.toString()}`, { token: activeToken || undefined });
      if (res.ok) {
        const d = await res.json();
        setSetsList(d.items || []);
        setSetTotal(d.total || 0);
        setSetTotalPages(d.total_pages || 1);
        if (Array.isArray(d.categories)) setQbCategories(d.categories);
      } else {
        setErrorMsg("Could not load Question Bank sets.");
      }
    } catch {
      setErrorMsg("Network error loading Question Bank sets.");
    } finally {
      setLoadingSets(false);
    }
  };

  useEffect(() => {
    fetchSets();
  }, [activeToken, selectedSetCat, selectedSetDiff, setPage, setSearch]);

  useEffect(() => {
    if (!openSetDownloadId) return;
    const onDoc = () => setOpenSetDownloadId(null);
    const onEsc = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOpenSetDownloadId(null);
    };
    document.addEventListener("click", onDoc);
    window.addEventListener("keydown", onEsc);
    return () => {
      document.removeEventListener("click", onDoc);
      window.removeEventListener("keydown", onEsc);
    };
  }, [openSetDownloadId]);

  useEffect(() => {
    setSetPage(1);
  }, [selectedSetCat, selectedSetDiff, setSearch]);

  // Support deep-link ?set=ID from Classroom rich cards
  useEffect(() => {
    if (typeof window === "undefined" || !activeToken) return;
    const sp = new URLSearchParams(window.location.search);
    const setParam = sp.get("set");
    if (setParam) {
      openSetForPractice({ id: setParam } as QuestionBankSetSummary);
    }
  }, [activeToken]);

  const openSetForPractice = async (setSummary: QuestionBankSetSummary) => {
    if (!activeToken) return;
    setLoadingOpenedSet(true);
    setOpenedSet(setSummary);
    setSelectedOptions({});
    setCheckedResults({});
    try {
      const res = await apiFetch(`/kb/question-bank-sets/${setSummary.id}?include_solutions=false`, {
        token: activeToken,
      });
      if (res.ok) {
        const d = await res.json();
        setOpenedSet(d.set);
        setSetQuestions(d.questions || []);
      }
    } finally {
      setLoadingOpenedSet(false);
    }
  };

  const openSeparateAnswerKeyModal = async (setSummary: QuestionBankSetSummary) => {
    if (!activeToken) return;
    setKeyModalSet(setSummary);
    setLoadingKeys(true);
    setKeyData(null);
    setKeyTab("key");
    try {
      const res = await apiFetch(`/kb/question-bank-sets/${setSummary.id}/solutions`, { token: activeToken });
      if (res.ok) setKeyData(await res.json());
    } finally {
      setLoadingKeys(false);
    }
  };

  const downloadSetDoc = (setSummary: QuestionBankSetSummary, fmt: "pdf" | "docx") => {
    const qs = new URLSearchParams({ format: fmt, download: "1" });
    if (activeToken) qs.set("token", activeToken);
    const url = `${getApiBase()}/api/v1/kb/question-bank-sets/${setSummary.id}/file?${qs.toString()}`;
    window.open(url, "_blank", "noopener,noreferrer");
  };

  const fetchPracticeQuestions = async () => {
    if (!activeToken) return;
    setLoadingDrill(true);
    setErrorMsg(null);
    try {
      const params = new URLSearchParams({ skip: String(drillPage * 25), limit: "25" });
      if (selectedCategory !== "all") params.set("category", selectedCategory);
      if (selectedCompany !== "all") params.set("company_name", selectedCompany);
      if (selectedDifficulty !== "all") params.set("difficulty", selectedDifficulty);
      if (searchQuery.trim()) params.set("search", searchQuery.trim());

      const res = await apiFetch(`/kb/questions/practice?${params.toString()}`, { token: activeToken });
      if (res.ok) {
        const data = await res.json();
        setItems(Array.isArray(data.items) ? data.items : []);
        setDrillTotal(typeof data.total === "number" ? data.total : 0);
        if (Array.isArray(data.categories)) setCategories(data.categories);
        if (Array.isArray(data.companies)) setCompanies(data.companies);
      }
    } finally {
      setLoadingDrill(false);
    }
  };

  useEffect(() => {
    if (viewMode === "drill") {
      fetchPracticeQuestions();
    }
  }, [viewMode, activeToken, selectedCategory, selectedCompany, selectedDifficulty, drillPage]);

  const activeQuestionList = openedSet ? setQuestions : items;

  const stats = useMemo(() => {
    const attempted = Object.keys(checkedResults).length;
    const correct = Object.values(checkedResults).filter((r) => r.is_correct).length;
    const accuracy = attempted > 0 ? Math.round((correct / attempted) * 100) : null;
    return { total: activeQuestionList.length, attempted, correct, accuracy };
  }, [activeQuestionList.length, checkedResults]);

  const handleCheckAnswer = async (qId: string) => {
    const selected = selectedOptions[qId];
    if (!selected || !activeToken) return;
    setCheckingId(qId);
    try {
      const res = await apiFetch(`/kb/questions/practice/${qId}/check`, {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({ selected_answer: selected }),
      });
      if (res.ok) {
        const data = await res.json();
        setCheckedResults((prev) => ({
          ...prev,
          [qId]: {
            is_correct: Boolean(data.is_correct),
            correct_answer: data.correct_answer,
            explanation: data.explanation,
          },
        }));
      }
    } finally {
      setCheckingId(null);
    }
  };

  const renderQuestionCard = (q: PracticeQuestionItem, idx: number) => {
    let options: string[] = [];
    if (q.options_json) {
      try {
        const parsed = JSON.parse(q.options_json);
        if (Array.isArray(parsed)) options = parsed.map(String);
      } catch {}
    }
    const chosen = selectedOptions[q.id];
    const result = checkedResults[q.id];

    return (
      <div
        key={q.id}
        className="rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 p-4 sm:p-5 space-y-3.5 shadow-2xs"
      >
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex flex-wrap items-center gap-1.5 text-[11px] font-bold">
            <span className="px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 font-mono">
              Q{q.number || idx + 1}
            </span>
            {q.category && (
              <span className="px-2 py-0.5 rounded-md bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300">
                {q.category}
              </span>
            )}
            {q.topic && (
              <span className="px-2 py-0.5 rounded-md bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300">
                {q.topic}
              </span>
            )}
          </div>
          <span
            className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold uppercase ${
              String(q.difficulty).toLowerCase() === "hard"
                ? "bg-rose-50 text-rose-700 dark:bg-rose-950/60 dark:text-rose-300"
                : String(q.difficulty).toLowerCase() === "easy"
                ? "bg-emerald-50 text-emerald-700 dark:bg-emerald-950/60 dark:text-emerald-300"
                : "bg-amber-50 text-amber-700 dark:bg-amber-950/60 dark:text-amber-300"
            }`}
          >
            {q.difficulty}
          </span>
        </div>

        <div className="text-sm sm:text-base font-bold text-slate-900 dark:text-white leading-relaxed">
          <MathText text={q.question_text} />
        </div>

        {options.length > 0 && (
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
            {options.map((opt, oIdx) => {
              const letter = String.fromCharCode(65 + oIdx);
              const isSelected = chosen === opt;
              const isRightAns =
                result &&
                (result.correct_answer.trim().toLowerCase() === opt.trim().toLowerCase() ||
                  result.correct_answer.trim().toUpperCase() === letter);
              let styleClass =
                "border-slate-200 dark:border-slate-700 hover:border-indigo-400 bg-slate-50/70 dark:bg-slate-900/60 text-slate-800 dark:text-slate-200";
              if (result) {
                if (isRightAns) {
                  styleClass =
                    "border-emerald-500 bg-emerald-50/80 dark:bg-emerald-950/40 text-emerald-900 dark:text-emerald-200";
                } else if (isSelected && !result.is_correct) {
                  styleClass =
                    "border-rose-500 bg-rose-50/80 dark:bg-rose-950/40 text-rose-900 dark:text-rose-200";
                }
              } else if (isSelected) {
                styleClass =
                  "border-indigo-600 bg-indigo-50/80 dark:bg-indigo-950/50 text-indigo-900 dark:text-indigo-200 ring-1 ring-indigo-500/40";
              }

              return (
                <button
                  key={`${q.id}_opt_${oIdx}`}
                  type="button"
                  disabled={Boolean(result)}
                  onClick={() => setSelectedOptions((prev) => ({ ...prev, [q.id]: opt }))}
                  className={`p-3 rounded-xl border text-left text-xs sm:text-sm font-medium transition-all flex items-start gap-2.5 cursor-pointer disabled:cursor-default ${styleClass}`}
                >
                  <span className="w-5 h-5 rounded-md bg-white dark:bg-slate-800 border border-slate-300 dark:border-slate-700 flex items-center justify-center text-[11px] font-black shrink-0 mt-0.5">
                    {letter}
                  </span>
                  <span className="flex-1">
                    <MathText text={opt} />
                  </span>
                </button>
              );
            })}
          </div>
        )}

        <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
          {!result ? (
            <button
              type="button"
              disabled={!chosen || checkingId === q.id}
              onClick={() => handleCheckAnswer(q.id)}
              className="px-4 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold disabled:opacity-40 flex items-center gap-1.5 cursor-pointer transition-all"
            >
              {checkingId === q.id ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <CheckCircle2 className="w-3.5 h-3.5" />}
              <span>Check Answer &amp; Reveal Solution</span>
            </button>
          ) : (
            <div className="w-full rounded-xl p-3.5 bg-slate-50 dark:bg-slate-900/90 border border-slate-200 dark:border-slate-700 space-y-1.5">
              <div className="flex items-center gap-2 text-xs font-extrabold">
                {result.is_correct ? (
                  <span className="text-emerald-600 flex items-center gap-1">
                    <CheckCircle2 className="w-4 h-4" /> Correct! Verified Answer: {result.correct_answer}
                  </span>
                ) : (
                  <span className="text-rose-600 flex items-center gap-1">
                    <XCircle className="w-4 h-4" /> Incorrect — Verified Answer: {result.correct_answer}
                  </span>
                )}
              </div>
              <p className="text-xs text-slate-600 dark:text-slate-300 leading-relaxed">
                <strong className="text-slate-800 dark:text-slate-100">Solution: </strong>
                <MathText text={result.explanation} />
              </p>
            </div>
          )}
        </div>
      </div>
    );
  };

  return (
    <div className="space-y-4 sm:space-y-5">
      {/* Header Banner */}
      <div className="bg-white dark:bg-[#111C31] p-4 sm:p-5 rounded-2xl border border-slate-200/90 dark:border-slate-800 shadow-2xs space-y-3">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div className="space-y-1">
            <div className="flex items-center gap-2 flex-wrap">
              <div className="p-1.5 rounded-xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400">
                <Database className="w-4 h-4 sm:w-5 sm:h-5" />
              </div>
              <h1 className="text-base sm:text-xl font-black text-slate-900 dark:text-white tracking-tight">
                Verified Question Bank Ecosystem
              </h1>
              <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold uppercase tracking-wide bg-emerald-50 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 border border-emerald-200/70">
                50 Sets · 2,500+ Qs
              </span>
            </div>
            <p className="text-xs text-slate-500 dark:text-slate-400 max-w-2xl">
              Practice complete 50-question sets online with hidden answers until you check, inspect separated Answer Keys &amp; detailed solutions, or download PDF &amp; Word (.docx) booklets.
            </p>
          </div>

          <div className="flex items-center gap-1.5 bg-slate-100 dark:bg-slate-800 p-1 rounded-xl shrink-0">
            <button
              type="button"
              onClick={() => {
                setOpenedSet(null);
                setViewMode("sets");
              }}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold flex items-center gap-1 cursor-pointer ${
                viewMode === "sets" ? "bg-indigo-600 text-white" : "text-slate-600 dark:text-slate-300"
              }`}
            >
              <Layers className="w-3.5 h-3.5" /> Question Bank Sets
            </button>
            <button
              type="button"
              onClick={() => {
                setOpenedSet(null);
                setViewMode("drill");
              }}
              className={`px-3 py-1.5 rounded-lg text-xs font-bold flex items-center gap-1 cursor-pointer ${
                viewMode === "drill" ? "bg-indigo-600 text-white" : "text-slate-600 dark:text-slate-300"
              }`}
            >
              <Sparkles className="w-3.5 h-3.5" /> Topic-Wise Drill
            </button>
          </div>
        </div>
      </div>

      {/* OPENED 50-QUESTION SET PRACTICE MODE */}
      {openedSet ? (
        <div className="space-y-4">
          <div className="rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div>
              <button
                type="button"
                onClick={() => setOpenedSet(null)}
                className="text-xs font-bold text-indigo-600 hover:underline flex items-center gap-1 mb-1 cursor-pointer"
              >
                <ArrowLeft className="w-3.5 h-3.5" /> Back to All 50 Question Bank Sets
              </button>
              <h2 className="text-base sm:text-lg font-black text-slate-900 dark:text-white">{openedSet.title}</h2>
              <p className="text-xs text-slate-500">
                {openedSet.category_display} · {setQuestions.length} Questions · {stats.attempted} checked ({stats.correct} correct)
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-2">
              <button
                type="button"
                onClick={() => openSeparateAnswerKeyModal(openedSet)}
                className="px-3 py-2 rounded-xl bg-amber-50 dark:bg-amber-950/60 border border-amber-200 dark:border-amber-800 text-amber-800 dark:text-amber-200 text-xs font-bold flex items-center gap-1.5 cursor-pointer"
              >
                <KeyRound className="w-3.5 h-3.5" /> Answer Key &amp; Solutions
              </button>
              <button
                type="button"
                onClick={() => downloadSetDoc(openedSet, "pdf")}
                className="px-3 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold flex items-center gap-1 cursor-pointer"
              >
                <Download className="w-3.5 h-3.5" /> PDF
              </button>
              <button
                type="button"
                onClick={() => downloadSetDoc(openedSet, "docx")}
                className="px-3 py-2 rounded-xl border border-slate-300 dark:border-slate-700 text-xs font-bold flex items-center gap-1 cursor-pointer"
              >
                <FileText className="w-3.5 h-3.5" /> Word DOCX
              </button>
            </div>
          </div>

          {loadingOpenedSet ? (
            <div className="py-16 flex justify-center"><Loader2 className="w-6 h-6 animate-spin text-indigo-600" /></div>
          ) : (
            <div className="space-y-4">
              {setQuestions.map((q, idx) => renderQuestionCard(q, idx))}
            </div>
          )}
        </div>
      ) : viewMode === "sets" ? (
        /* 50 QUESTION BANK SETS CATALOG */
        <div className="space-y-4">
          <div className="bg-white dark:bg-[#111C31] p-3.5 rounded-2xl border border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-3 gap-2.5">
            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                value={setSearch}
                onChange={(e) => setSetSearch(e.target.value)}
                placeholder="Search set, exam, company, topic..."
                className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs"
              />
            </div>
            <select
              value={selectedSetCat}
              onChange={(e) => setSelectedSetCat(e.target.value)}
              className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs font-semibold"
            >
              <option value="all">All 14 Categories ({setTotal} Sets)</option>
              {qbCategories.map((c) => (
                <option key={c.slug} value={c.slug}>{c.name}</option>
              ))}
            </select>
            <select
              value={selectedSetDiff}
              onChange={(e) => setSelectedSetDiff(e.target.value)}
              className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs font-semibold"
            >
              <option value="all">All Difficulty Levels</option>
              <option value="Easy">Easy</option>
              <option value="Medium">Medium</option>
              <option value="Hard">Hard</option>
            </select>
          </div>

          {loadingSets ? (
            <div className="py-16 flex justify-center"><Loader2 className="w-6 h-6 animate-spin text-indigo-600" /></div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {setsList.map((s) => (
                <div
                  key={s.id}
                  className="rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 p-4 flex flex-col justify-between space-y-3 hover:shadow-md transition-all"
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between gap-2 text-[10px] font-bold uppercase">
                      <span className="px-2 py-0.5 rounded-md bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300 truncate">
                        {s.category_display}
                      </span>
                      <span className="px-2 py-0.5 rounded-full bg-emerald-50 dark:bg-emerald-950/60 text-emerald-700 dark:text-emerald-300 shrink-0">
                        {s.total_questions} Qs · {s.pages_count} Pages
                      </span>
                    </div>
                    <h3 className="text-sm font-extrabold text-slate-900 dark:text-white leading-snug line-clamp-2">
                      {s.title}
                    </h3>
                    <p className="text-xs text-slate-500 line-clamp-2">{s.description}</p>
                    <div className="text-[11px] text-slate-400">
                      {s.exam_name || s.company_name || s.subject} · {s.difficulty}
                    </div>
                  </div>

                  <div className="space-y-2 pt-2 border-t border-slate-100 dark:border-slate-800">
                    <button
                      type="button"
                      onClick={() => openSetForPractice(s)}
                      className="w-full py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold flex items-center justify-center gap-1.5 cursor-pointer"
                    >
                      <BookOpen className="w-3.5 h-3.5" /> Practice {s.total_questions} Questions Online
                    </button>
                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => openSeparateAnswerKeyModal(s)}
                        className="flex-1 py-1.5 px-2 rounded-lg bg-amber-50 dark:bg-amber-950/50 text-amber-800 dark:text-amber-300 text-[11px] font-bold flex items-center justify-center gap-1 cursor-pointer"
                      >
                        <KeyRound className="w-3 h-3" /> Key
                      </button>
                      <div className="relative flex-1" onClick={(e) => e.stopPropagation()}>
                        <button
                          type="button"
                          onClick={() => setOpenSetDownloadId(openSetDownloadId === s.id ? null : s.id)}
                          className="w-full py-1.5 px-2.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold flex items-center justify-center gap-1 cursor-pointer"
                          title="Download PDF or Word"
                        >
                          <Download className="w-3 h-3" /> <span>Download</span>
                        </button>
                        {openSetDownloadId === s.id && (
                          <div className="absolute right-0 bottom-full mb-2 w-48 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 shadow-2xl p-1.5 z-30 space-y-1">
                            <button
                              type="button"
                              onClick={() => {
                                setOpenSetDownloadId(null);
                                downloadSetDoc(s, "pdf");
                              }}
                              className="w-full flex items-center gap-2 px-2.5 py-2 rounded-lg hover:bg-emerald-50 dark:hover:bg-emerald-950/50 text-left text-xs font-bold text-slate-800 dark:text-slate-100 cursor-pointer"
                            >
                              <Download className="w-3.5 h-3.5 text-emerald-600" />
                              <span>PDF (.pdf)</span>
                            </button>
                            <button
                              type="button"
                              onClick={() => {
                                setOpenSetDownloadId(null);
                                downloadSetDoc(s, "docx");
                              }}
                              className="w-full flex items-center gap-2 px-2.5 py-2 rounded-lg hover:bg-blue-50 dark:hover:bg-blue-950/50 text-left text-xs font-bold text-slate-800 dark:text-slate-100 cursor-pointer"
                            >
                              <FileText className="w-3.5 h-3.5 text-blue-600" />
                              <span>Word (.docx)</span>
                            </button>
                          </div>
                        )}
                      </div>
                      {canShareToClassroom && (
                        <button
                          type="button"
                          onClick={() => setShareSetTarget(s)}
                          title="Share Set to Classroom"
                          className="py-1.5 px-2 rounded-lg border border-indigo-200 bg-indigo-50 text-indigo-700 cursor-pointer"
                        >
                          <Share2 className="w-3.5 h-3.5" />
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}

          {setTotalPages > 1 && (
            <div className="flex items-center justify-between text-xs pt-2">
              <span className="text-slate-500">Page {setPage} of {setTotalPages} ({setTotal} Question Bank Sets)</span>
              <div className="flex gap-2">
                <button type="button" disabled={setPage <= 1} onClick={() => setSetPage((p) => p - 1)} className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 cursor-pointer flex items-center gap-1">
                  <ChevronLeft className="w-3.5 h-3.5" /> Prev
                </button>
                <button type="button" disabled={setPage >= setTotalPages} onClick={() => setSetPage((p) => p + 1)} className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 cursor-pointer flex items-center gap-1">
                  Next <ChevronRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          )}
        </div>
      ) : (
        /* INDIVIDUAL TOPIC DRILL MODE (2,500+ Qs PAGINATED) */
        <div className="space-y-4">
          <div className="bg-white dark:bg-[#111C31] p-3.5 rounded-2xl border border-slate-200 dark:border-slate-800 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    setDrillPage(0);
                    fetchPracticeQuestions();
                  }
                }}
                placeholder="Search topic or keyword..."
                className="w-full pl-9 pr-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs"
              />
            </div>
            <select value={selectedCategory} onChange={(e) => { setSelectedCategory(e.target.value); setDrillPage(0); }} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs font-semibold">
              <option value="all">All Categories</option>
              {categories.map((cat) => <option key={cat} value={cat}>{cat}</option>)}
            </select>
            <select value={selectedCompany} onChange={(e) => { setSelectedCompany(e.target.value); setDrillPage(0); }} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs font-semibold">
              <option value="all">All Companies</option>
              {companies.map((c) => <option key={c} value={c}>{c}</option>)}
            </select>
            <select value={selectedDifficulty} onChange={(e) => { setSelectedDifficulty(e.target.value); setDrillPage(0); }} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-900 text-xs font-semibold">
              <option value="all">All Difficulty Levels</option>
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </div>

          {loadingDrill ? (
            <div className="py-16 flex justify-center"><Loader2 className="w-6 h-6 animate-spin text-indigo-600" /></div>
          ) : items.length === 0 ? (
            <div className="py-12 text-center rounded-2xl bg-white dark:bg-[#111C31] border border-slate-200 dark:border-slate-800 text-xs text-slate-500">
              No questions matched your filter.
            </div>
          ) : (
            <>
              <div className="space-y-4">{items.map((q, idx) => renderQuestionCard(q, drillPage * 25 + idx))}</div>
              <div className="flex items-center justify-between text-xs pt-2">
                <span className="text-slate-500">Showing {drillPage * 25 + 1}-{Math.min((drillPage + 1) * 25, drillTotal)} of {drillTotal} questions</span>
                <div className="flex gap-2">
                  <button type="button" disabled={drillPage <= 0} onClick={() => setDrillPage((p) => p - 1)} className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 cursor-pointer">
                    Prev
                  </button>
                  <button type="button" disabled={(drillPage + 1) * 25 >= drillTotal} onClick={() => setDrillPage((p) => p + 1)} className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 font-bold disabled:opacity-40 cursor-pointer">
                    Next
                  </button>
                </div>
              </div>
            </>
          )}
        </div>
      )}

      {/* SEPARATE ANSWER KEY & SOLUTIONS MODAL */}
      {keyModalSet && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/75 backdrop-blur-xs">
          <div className="w-full max-w-3xl max-h-[88vh] flex flex-col rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 shadow-2xl overflow-hidden">
            <div className="p-4 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
              <div>
                <h3 className="text-sm font-black text-slate-900 dark:text-white">{keyModalSet.title}</h3>
                <p className="text-[11px] text-slate-500">Verified Answer Key &amp; Step-by-Step Explanations</p>
              </div>
              <button type="button" onClick={() => setKeyModalSet(null)} className="cursor-pointer"><X className="w-4 h-4" /></button>
            </div>
            <div className="px-4 pt-2 flex gap-2 border-b border-slate-200 dark:border-slate-800">
              <button type="button" onClick={() => setKeyTab("key")} className={`px-3 py-2 text-xs font-bold border-b-2 cursor-pointer ${keyTab === "key" ? "border-indigo-600 text-indigo-600" : "border-transparent text-slate-500"}`}>
                Answer Key Table
              </button>
              <button type="button" onClick={() => setKeyTab("solutions")} className={`px-3 py-2 text-xs font-bold border-b-2 cursor-pointer ${keyTab === "solutions" ? "border-indigo-600 text-indigo-600" : "border-transparent text-slate-500"}`}>
                Detailed Solutions
              </button>
            </div>
            <div className="flex-1 overflow-y-auto p-4 text-xs space-y-2.5">
              {loadingKeys ? (
                <div className="py-12 flex justify-center"><Loader2 className="w-6 h-6 animate-spin text-indigo-600" /></div>
              ) : keyTab === "key" ? (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  {(keyData?.answer_key || []).map((k) => (
                    <div key={k.question_id} className="p-2.5 rounded-lg border border-slate-200 dark:border-slate-800 flex items-center justify-between gap-2">
                      <span className="font-mono font-bold text-indigo-600">Q{k.number}</span>
                      <span className="font-bold text-slate-800 dark:text-slate-100 truncate">{k.correct_answer}</span>
                      <span className="text-[10px] text-slate-400 shrink-0">{k.difficulty}</span>
                    </div>
                  ))}
                </div>
              ) : (
                (keyData?.solutions || []).map((sol) => (
                  <div key={sol.question_id} className="p-3 rounded-xl border border-slate-200 dark:border-slate-800 space-y-1">
                    <div className="font-bold text-emerald-700 dark:text-emerald-400">
                      Q{sol.number} · Answer: {sol.correct_answer}
                    </div>
                    {sol.formula && <div className="text-[11px] font-mono text-indigo-600 dark:text-indigo-300">Formula / Concept: {sol.formula}</div>}
                    <p className="text-slate-600 dark:text-slate-300 leading-relaxed">{sol.explanation}</p>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>
      )}

      <ShareToClassroomModal
        open={Boolean(shareSetTarget)}
        onClose={() => setShareSetTarget(null)}
        resourceType="question_bank_set"
        resourceId={shareSetTarget?.id || ""}
        resourceTitle={shareSetTarget?.title || ""}
      />
    </div>
  );
}
