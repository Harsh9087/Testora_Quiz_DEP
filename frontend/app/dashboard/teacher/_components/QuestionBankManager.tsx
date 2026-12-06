"use client";

import { useState, useEffect } from "react";
import { BookOpen, Plus, RefreshCw, X, ChevronDown, Trash2, CheckCircle2, Building2, Database, Layers } from "lucide-react";
import { apiFetch } from "../../../../lib/api";
import { useAuthStore } from "../../../../store/authStore";
import { useToast } from "../../../../components/Toast";
import MathText from "../../../../components/MathText";
import QuestionBankPractice from "../../student/_components/QuestionBankPractice";

export default function QuestionBankManager() {
  const { token } = useAuthStore();
  const { showToast } = useToast();

  const [qbViewTab, setQbViewTab] = useState<"sets" | "custom">("sets");
  const [isExpanded, setIsExpanded] = useState(true);
  const [bankQuestions, setBankQuestions] = useState<any[]>([]);
  const [loadingBank, setLoadingBank] = useState(false);
  const [bankSearch, setBankSearch] = useState("");
  const [bankDifficulty, setBankDifficulty] = useState("");
  const [bankCategory, setBankCategory] = useState("all");
  const [bankScope, setBankScope] = useState("all");
  const [showAddBankModal, setShowAddBankModal] = useState(false);
  const [deleteTargetId, setDeleteTargetId] = useState<string | null>(null);

  // Form states for creating bank question
  const [newBankText, setNewBankText] = useState("");
  const [newBankType, setNewBankType] = useState("MCQ");
  const [newBankDiff, setNewBankDiff] = useState("medium");
  const [newBankCategory, setNewBankCategory] = useState("Quantitative Aptitude");
  const [newBankCompany, setNewBankCompany] = useState("");
  const [newBankTopic, setNewBankTopic] = useState("");
  const [newBankExplanation, setNewBankExplanation] = useState("");
  const [newBankOptions, setNewBankOptions] = useState(["", "", "", ""]);
  const [newBankCorrect, setNewBankCorrect] = useState("");

  const fetchBankQuestions = async (isManual = false) => {
    if (!token) return;
    setLoadingBank(true);
    try {
      let url = "/kb/questions/bank";
      const params = new URLSearchParams();
      params.append("limit", "120");
      if (bankSearch.trim()) params.append("search", bankSearch.trim());
      if (bankDifficulty) params.append("difficulty", bankDifficulty);
      if (bankCategory && bankCategory !== "all") params.append("category", bankCategory);
      if (bankScope && bankScope !== "all") params.append("scope", bankScope);
      if (params.toString()) url += `?${params.toString()}`;

      const res = await apiFetch(url, { token });
      if (res.ok) {
        const data = await res.json();
        setBankQuestions(Array.isArray(data) ? data : []);
        if (isManual) {
          showToast("Question Bank refreshed", "success");
        }
      } else {
        if (isManual) {
          showToast("Could not refresh question bank", "error");
        }
      }
    } catch (err) {
      console.warn("Question bank fetch notice:", err);
      if (isManual) {
        showToast("Network error while fetching question bank", "error");
      }
    } finally {
      setLoadingBank(false);
    }
  };

  useEffect(() => {
    if (token) {
      fetchBankQuestions();
    }
  }, [token, bankDifficulty, bankCategory, bankScope]);

  const handleCreateBankQuestion = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const payload: any = {
        question_text: newBankText,
        question_type: newBankType,
        difficulty: newBankDiff,
        category: newBankCategory,
        subject_id: newBankCategory,
        company_name: newBankCompany.trim() || null,
        topic: newBankTopic.trim() || "General",
        explanation: newBankExplanation.trim() || null,
        correct_answer: newBankCorrect,
      };
      if (newBankType === "MCQ") {
        payload.options_json = JSON.stringify(newBankOptions.filter((o) => o.trim() !== ""));
      }

      const res = await apiFetch("/kb/questions/bank", {
        token,
        method: "POST",
        body: JSON.stringify(payload),
      });

      if (res.ok) {
        showToast("Question added to Question Bank!", "success");
        setShowAddBankModal(false);
        setNewBankText("");
        setNewBankCorrect("");
        setNewBankTopic("");
        setNewBankCompany("");
        setNewBankExplanation("");
        setNewBankOptions(["", "", "", ""]);
        fetchBankQuestions();
        window.dispatchEvent(new CustomEvent("refresh-sidebar-stats"));
      } else {
        showToast("Failed to add question to bank", "error");
      }
    } catch {
      showToast("Network error while adding question", "error");
    }
  };

  const handleConfirmDeleteQuestion = async () => {
    if (!deleteTargetId || !token) return;
    try {
      const res = await apiFetch(`/kb/questions/${deleteTargetId}`, {
        token,
        method: "DELETE",
      });
      if (res.ok) {
        showToast("Question removed from Question Bank", "success");
        setDeleteTargetId(null);
        fetchBankQuestions();
        window.dispatchEvent(new CustomEvent("refresh-sidebar-stats"));
      } else {
        showToast("You can only delete questions in your workspace.", "error");
      }
    } catch {
      showToast("Network error deleting question", "error");
    }
  };

  return (
    <div className="space-y-4">
      {/* Top Switcher between 50 Curated Question Sets & Teacher Custom Bank */}
      <div className="flex flex-wrap items-center justify-between gap-2 bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl p-2 shadow-2xs">
        <div className="flex flex-wrap items-center gap-1.5">
          <button
            type="button"
            onClick={() => setQbViewTab("sets")}
            className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all cursor-pointer ${
              qbViewTab === "sets"
                ? "bg-blue-600 text-white shadow-xs"
                : "text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800"
            }`}
          >
            <Layers className="w-3.5 h-3.5" />
            <span>50 Question Bank Sets (2,500 Qs · PDF/Word)</span>
          </button>
          <button
            type="button"
            onClick={() => setQbViewTab("custom")}
            className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all cursor-pointer ${
              qbViewTab === "custom"
                ? "bg-blue-600 text-white shadow-xs"
                : "text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800"
            }`}
          >
            <Database className="w-3.5 h-3.5" />
            <span>My Custom Question Bank ({bankQuestions.length})</span>
          </button>
        </div>
        <button
          type="button"
          onClick={() => {
            setQbViewTab("custom");
            setShowAddBankModal(true);
          }}
          className="px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
        >
          <Plus className="w-3.5 h-3.5" />
          <span>Add Custom Question</span>
        </button>
      </div>

      {qbViewTab === "sets" ? (
        <QuestionBankPractice />
      ) : (
        <div className="bg-[#FFFFFF] dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-sm transition-all overflow-hidden">
      
      {/* ─── DROPDOWN ACCORDION HEADER ─── */}
      <div 
        onClick={() => setIsExpanded(!isExpanded)}
        className="p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 cursor-pointer hover:bg-[#F8FAFC] dark:hover:bg-[#17243A]/50 transition-colors select-none"
      >
        <div className="flex items-center gap-3">
          <div className="p-2.5 bg-blue-50 text-blue-600 dark:bg-blue-900/30 dark:text-blue-400 rounded-xl border border-blue-200 dark:border-blue-800 shrink-0">
            <BookOpen className="h-5 w-5" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h2 className="text-base font-bold text-[#111827] dark:text-[#F1F5F9]">
                Question Bank Studio
              </h2>
              <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-blue-50 text-blue-600 dark:bg-blue-900/30 dark:text-blue-400">
                {bankQuestions.length} Questions
              </span>
            </div>
            <p className="text-xs text-[#64748B] dark:text-[#A3B1C6] mt-0.5">
              Browse, filter, and manage reusable questions across curriculum topics.
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2 justify-between sm:justify-end w-full sm:w-auto">
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              setShowAddBankModal(true);
            }}
            className="btn-primary flex items-center gap-1.5 text-xs py-2 px-3.5 shrink-0 shadow-xs cursor-pointer"
          >
            <Plus className="h-4 w-4" />
            <span>Add Question</span>
          </button>

          <div className={`p-2 rounded-xl border border-[#E2E8F0] dark:border-[#263449] text-[#64748B] dark:text-[#A3B1C6] transition-transform duration-200 ${isExpanded ? "rotate-180 bg-[#F1F5F9] dark:bg-[#17243A]" : ""}`}>
            <ChevronDown className="h-4 w-4" />
          </div>
        </div>
      </div>

      {/* ─── DROPDOWN BODY CONTENT ─── */}
      {isExpanded && (
        <div className="p-5 pt-0 space-y-5 border-t border-[#E2E8F0] dark:border-[#263449] animate-in fade-in slide-in-from-top-2 duration-200">
          
          {/* Filter Bar */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-2.5 pt-3 sm:pt-4">
            <input
              type="text"
              value={bankSearch}
              onChange={(e) => setBankSearch(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && fetchBankQuestions()}
              placeholder="Search question, topic, company..."
              className="w-full lg:col-span-2 bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-xl px-3 py-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
            />

            <select
              value={bankCategory}
              onChange={(e) => setBankCategory(e.target.value)}
              className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-xl px-3 py-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
            >
              <option value="all">All Categories</option>
              <option value="Quantitative Aptitude">Quantitative Aptitude</option>
              <option value="Logical Reasoning">Logical Reasoning</option>
              <option value="Verbal Ability">Verbal Ability</option>
              <option value="Programming Fundamentals">Programming Fundamentals</option>
              <option value="Technical Subjects">Technical Subjects</option>
              <option value="DSA & Problem Solving">DSA &amp; Problem Solving</option>
            </select>

            <select
              value={bankScope}
              onChange={(e) => setBankScope(e.target.value)}
              className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-xl px-3 py-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
            >
              <option value="all">All Authorized</option>
              <option value="curated">Curated Library</option>
              <option value="my_bank">My Workspace Bank</option>
            </select>

            <div className="flex items-center gap-2">
              <select
                value={bankDifficulty}
                onChange={(e) => setBankDifficulty(e.target.value)}
                className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-xl px-3 py-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
              >
                <option value="">All Levels</option>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
              </select>

              <button
                type="button"
                onClick={() => fetchBankQuestions(true)}
                className="px-3 py-2 bg-[#F1F5F9] dark:bg-[#17243A] hover:bg-[#E2E8F0] dark:hover:bg-[#263449] text-[#111827] dark:text-[#F1F5F9] rounded-xl text-xs font-semibold transition-all flex items-center justify-center shrink-0 cursor-pointer"
                title="Refresh Question Bank"
              >
                <RefreshCw className={`h-3.5 w-3.5 ${loadingBank ? "animate-spin" : ""}`} />
              </button>
            </div>
          </div>

          {/* Question List Cards */}
          <div className="space-y-3 max-h-[500px] overflow-y-auto pr-1">
            {bankQuestions.length === 0 ? (
              <div className="bg-[#F8FAFC]/50 dark:bg-[#17243A]/50 border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-8 text-center text-xs text-[#64748B] dark:text-[#A3B1C6]">
                No questions found in bank matching your filters. Add questions using the button above.
              </div>
            ) : (
              bankQuestions.map((q, idx) => {
                let optionsList: string[] = [];
                try {
                  optionsList = q.options_json ? JSON.parse(q.options_json) : [];
                } catch {}

                return (
                  <div
                    key={q.id || idx}
                    className="bg-[#FFFFFF] dark:bg-[#17243A]/40 border border-[#E2E8F0] dark:border-[#263449] rounded-xl p-4 space-y-3 shadow-2xs"
                  >
                    <div className="flex items-start justify-between gap-3">
                      <div className="space-y-1 flex-1">
                        <div className="flex items-center gap-2 flex-wrap text-[10px] font-semibold uppercase tracking-wider">
                          <span className="px-2 py-0.5 rounded bg-blue-50 text-blue-600 dark:bg-blue-900/30 dark:text-blue-400">
                            {q.category || q.subject_name || "General"}
                          </span>
                          {q.company_name && (
                            <span className="px-2 py-0.5 rounded bg-indigo-50 text-indigo-600 dark:bg-indigo-950/50 dark:text-indigo-300 inline-flex items-center gap-1">
                              <Building2 className="w-3 h-3" /> {q.company_name}
                            </span>
                          )}
                          <span className="px-2 py-0.5 rounded bg-blue-50 dark:bg-blue-950/40 text-blue-600 dark:text-blue-400">
                            {q.difficulty || "medium"}
                          </span>
                          <span className="px-2 py-0.5 rounded bg-purple-50 dark:bg-purple-950/40 text-purple-600 dark:text-purple-400">
                            {q.question_type}
                          </span>
                          {q.is_public_practice ? (
                            <span className="px-2 py-0.5 rounded bg-emerald-50 dark:bg-emerald-950/40 text-emerald-700 dark:text-emerald-300">
                              Curated
                            </span>
                          ) : (
                            <span className="px-2 py-0.5 rounded bg-amber-50 dark:bg-amber-950/40 text-amber-700 dark:text-amber-300">
                              My Workspace
                            </span>
                          )}
                          {q.topic && <span className="text-[#64748B] dark:text-[#A3B1C6] font-normal">Topic: {q.topic}</span>}
                        </div>
                        <h3 className="text-sm font-semibold text-[#111827] dark:text-[#F1F5F9] pt-1">
                          <MathText text={`${idx + 1}. ${q.question_text}`} />
                        </h3>
                      </div>
                      {q.can_manage && (
                        <button
                          type="button"
                          onClick={() => setDeleteTargetId(q.id)}
                          className="p-1.5 rounded-lg text-slate-400 hover:text-rose-600 hover:bg-rose-50 dark:hover:bg-rose-950/40 cursor-pointer shrink-0"
                          title="Delete custom question"
                        >
                          <Trash2 className="h-3.5 w-3.5" />
                        </button>
                      )}
                    </div>

                    {/* Options list if MCQ */}
                    {optionsList.length > 0 && (
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1">
                        {optionsList.map((opt, oIdx) => (
                          <div
                            key={oIdx}
                            className={`px-3 py-1.5 rounded-lg text-xs border ${
                              opt === q.correct_answer || String.fromCharCode(65 + oIdx) === q.correct_answer
                                ? "bg-emerald-50 dark:bg-emerald-950/30 border-emerald-300 dark:border-emerald-800 text-emerald-700 dark:text-emerald-300 font-semibold"
                                : "bg-[#F8FAFC] dark:bg-[#17243A] border-[#E2E8F0] dark:border-[#263449] text-[#111827] dark:text-[#F1F5F9]"
                            }`}
                          >
                            <span className="font-bold mr-2">{String.fromCharCode(65 + oIdx)}.</span>
                            <MathText text={opt} />
                          </div>
                        ))}
                      </div>
                    )}

                    {/* Verified Answer & Explanation */}
                    <div className="rounded-lg bg-[#F8FAFC] dark:bg-[#17243A]/70 border border-[#E2E8F0] dark:border-[#263449] px-3 py-2 text-[11px] space-y-0.5">
                      <div className="font-bold text-emerald-700 dark:text-emerald-300 flex items-center gap-1">
                        <CheckCircle2 className="h-3.5 w-3.5" />
                        <span>Answer: {q.correct_answer}</span>
                      </div>
                      {q.explanation && (
                        <p className="text-[#64748B] dark:text-[#A3B1C6] leading-relaxed">
                          <MathText text={q.explanation} />
                        </p>
                      )}
                    </div>
                  </div>
                );
              })
            )}
          </div>
        </div>
      )}

      {/* Add Bank Question Modal */}
      {showAddBankModal && (
        <div 
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-xs p-3 sm:p-4"
          onClick={() => setShowAddBankModal(false)}
        >
          <div 
            className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl max-w-lg w-full mx-3 sm:mx-auto p-4 sm:p-6 space-y-4 shadow-2xl max-h-[92vh] flex flex-col overflow-y-auto"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between border-b border-[#E2E8F0] dark:border-[#263449] pb-3 shrink-0">
              <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9]">Add Custom Question to Bank</h3>
              <button
                onClick={() => setShowAddBankModal(false)}
                className="text-[#64748B] hover:text-[#111827] dark:hover:text-white p-1"
              >
                <X className="h-4 w-4" />
              </button>
            </div>

            <form onSubmit={handleCreateBankQuestion} className="space-y-3 text-xs">
              <div>
                <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Question Text</label>
                <textarea
                  required
                  value={newBankText}
                  onChange={(e) => setNewBankText(e.target.value)}
                  placeholder="Enter question wording..."
                  className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
                  rows={3}
                />
              </div>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 sm:gap-2">
                <div>
                  <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Type</label>
                  <select
                    value={newBankType}
                    onChange={(e) => setNewBankType(e.target.value)}
                    className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
                  >
                    <option value="MCQ">Multiple Choice</option>
                    <option value="True_False">True / False</option>
                    <option value="Subjective">Subjective / Written</option>
                  </select>
                </div>

                <div>
                  <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Difficulty</label>
                  <select
                    value={newBankDiff}
                    onChange={(e) => setNewBankDiff(e.target.value)}
                    className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
                  >
                    <option value="easy">Easy</option>
                    <option value="medium">Medium</option>
                    <option value="hard">Hard</option>
                  </select>
                </div>
              </div>

              {newBankType === "MCQ" && (
                <div className="space-y-2">
                  <label className="block font-semibold text-[#111827] dark:text-[#F1F5F9]">Options</label>
                  {newBankOptions.map((opt, oIdx) => (
                    <input
                      key={oIdx}
                      type="text"
                      placeholder={`Option ${String.fromCharCode(65 + oIdx)}`}
                      value={opt}
                      onChange={(e) => {
                        const copy = [...newBankOptions];
                        copy[oIdx] = e.target.value;
                        setNewBankOptions(copy);
                      }}
                      className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
                    />
                  ))}
                </div>
              )}

              <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 sm:gap-2">
                <div>
                  <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Category</label>
                  <select
                    value={newBankCategory}
                    onChange={(e) => setNewBankCategory(e.target.value)}
                    className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9]"
                  >
                    <option value="Quantitative Aptitude">Quantitative Aptitude</option>
                    <option value="Logical Reasoning">Logical Reasoning</option>
                    <option value="Verbal Ability">Verbal Ability</option>
                    <option value="Programming Fundamentals">Programming Fundamentals</option>
                    <option value="Technical Subjects">Technical Subjects</option>
                    <option value="DSA & Problem Solving">DSA &amp; Problem Solving</option>
                  </select>
                </div>
                <div>
                  <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Topic</label>
                  <input
                    type="text"
                    value={newBankTopic}
                    onChange={(e) => setNewBankTopic(e.target.value)}
                    placeholder="e.g. Time & Work, SQL"
                    className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9]"
                  />
                </div>
                <div>
                  <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Company (Optional)</label>
                  <input
                    type="text"
                    value={newBankCompany}
                    onChange={(e) => setNewBankCompany(e.target.value)}
                    placeholder="e.g. TCS, Infosys"
                    className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9]"
                  />
                </div>
              </div>

              <div>
                <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Correct Answer</label>
                <input
                  type="text"
                  required
                  value={newBankCorrect}
                  onChange={(e) => setNewBankCorrect(e.target.value)}
                  placeholder="e.g. Option text or A/B/C/D"
                  className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-blue-600"
                />
              </div>

              <div>
                <label className="block font-semibold mb-1 text-[#111827] dark:text-[#F1F5F9]">Explanation / Solution (Optional)</label>
                <textarea
                  rows={2}
                  value={newBankExplanation}
                  onChange={(e) => setNewBankExplanation(e.target.value)}
                  placeholder="Step-by-step rationale shown after grading or practice..."
                  className="w-full bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449] rounded-lg p-2 text-xs text-[#111827] dark:text-[#F1F5F9]"
                />
              </div>

              <div className="pt-2 flex items-center justify-end gap-2">
                <button
                  type="button"
                  onClick={() => setShowAddBankModal(false)}
                  className="px-4 py-2 border border-[#E2E8F0] dark:border-[#263449] text-[#64748B] dark:text-[#A3B1C6] hover:bg-[#F1F5F9] dark:hover:bg-[#17243A] rounded-lg text-xs font-semibold cursor-pointer"
                >
                  Cancel
                </button>
                <button type="submit" className="btn-primary">
                  Save to Question Bank
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
      {/* Delete Confirmation Modal */}
      {deleteTargetId && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-xs p-4"
          onClick={() => setDeleteTargetId(null)}
        >
          <div
            className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl max-w-sm w-full p-5 space-y-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <h3 className="text-sm font-bold text-[#111827] dark:text-[#F1F5F9]">Delete Question?</h3>
            <p className="text-xs text-[#64748B] dark:text-[#A3B1C6]">
              Remove this question from your workspace Question Bank?
            </p>
            <div className="flex items-center justify-end gap-2">
              <button
                type="button"
                onClick={() => setDeleteTargetId(null)}
                className="px-4 py-2 rounded-xl border border-[#E2E8F0] dark:border-[#263449] text-xs font-semibold text-[#64748B] cursor-pointer"
              >
                Cancel
              </button>
              <button
                type="button"
                onClick={handleConfirmDeleteQuestion}
                className="px-4 py-2 rounded-xl bg-rose-600 hover:bg-rose-700 text-white text-xs font-bold cursor-pointer"
              >
                Yes, Delete
              </button>
            </div>
          </div>
        </div>
      )}
        </div>
      )}
    </div>
  );
}
