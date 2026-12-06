"use client";

import React, { useEffect, useMemo, useRef, useState } from "react";
import {
  Archive,
  Bell,
  BookOpen,
  CalendarClock,
  CheckCircle2,
  ClipboardList,
  Database,
  Flag,
  FolderOpen,
  GraduationCap,
  Loader2,
  Megaphone,
  MessageSquare,
  Paperclip,
  Pin,
  Plus,
  Reply,
  Search,
  Send,
  Settings,
  Shield,
  Sparkles,
  Trash2,
  UserPlus,
  Users,
  X,
} from "lucide-react";
import { apiFetch, getApiBase, getWebSocketUrl } from "@/lib/api";
import { useAuthStore } from "@/store/authStore";
import { RichResourceCard, LiveResourceInfo } from "./RichResourceCard";

interface ClassroomSummary {
  id: string;
  name: string;
  code: string;
  description?: string | null;
  subject_name?: string | null;
  department_name?: string | null;
  semester_batch?: string | null;
  cover_color?: string;
  teacher_name?: string;
  chat_mode: "all_members" | "announcements_only" | "read_only";
  allow_student_attachments: boolean;
  is_archived: boolean;
  is_manager: boolean;
  member_count: number;
  unread_count: number;
  assignments_count: number;
  resources_count: number;
  latest_message_preview?: string | null;
}

interface DirectorySource {
  id: string;
  name: string;
  student_count: number;
  students: { id: string; name: string; email?: string | null; roll_number?: string | null; department?: string | null }[];
}

function resolveWorkspaceTab(tab?: string | null, view?: string | null): string {
  const t = (tab || "").toLowerCase();
  if (t === "chats" || t === "chat") return "chat";
  if (t === "tasks" || t === "assignments") return "assignments";
  if (t === "materials" || t === "announcements" || t === "members" || t === "overview") return t;
  if (t) return t;
  const v = (view || "").toLowerCase();
  if (v === "chats" || v === "chat") return "chat";
  if (v === "announcements") return "announcements";
  if (v === "assignments" || v === "tasks") return "assignments";
  if (v === "materials") return "materials";
  if (v === "members") return "members";
  if (v === "overview") return "overview";
  return "overview";
}

export function ClassroomWorkspace({
  initialClassroomId,
  initialTab,
  initialView,
}: {
  initialClassroomId?: string | null;
  initialTab?: string | null;
  initialView?: string | null;
}) {
  const { token, role } = useAuthStore();
  const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
  const isTeacherOrAdmin = role === "teacher" || role === "inst_admin" || role === "super_admin";

  const workspacePanelRef = useRef<HTMLDivElement | null>(null);
  const [classrooms, setClassrooms] = useState<ClassroomSummary[]>([]);
  const [selectedId, setSelectedId] = useState<string>(initialClassroomId || "");
  const [activeTab, setActiveTab] = useState<string>(() => resolveWorkspaceTab(initialTab, initialView));
  const [loadingList, setLoadingList] = useState(true);
  const [includeArchived, setIncludeArchived] = useState(false);

  // Active Classroom Detail States
  const [detail, setDetail] = useState<any>(null);
  const [messages, setMessages] = useState<any[]>([]);
  const [resources, setResources] = useState<any[]>([]);
  const [announcements, setAnnouncements] = useState<any[]>([]);
  const [assignments, setAssignments] = useState<any[]>([]);
  const [resourceFilter, setResourceFilter] = useState("all");
  const [chatSearch, setChatSearch] = useState("");
  const [pinnedOnly, setPinnedOnly] = useState(false);

  // Composer State
  const [msgText, setMsgText] = useState("");
  const [replyTo, setReplyTo] = useState<any>(null);
  const [sendingMsg, setSendingMsg] = useState(false);
  const [uploadingAttach, setUploadingAttach] = useState(false);
  const [pendingAttach, setPendingAttach] = useState<{ url: string; name: string } | null>(null);
  const [chatError, setChatError] = useState<string | null>(null);

  // Modals: Create Classroom / Resource Picker / Announcement / Assignment / Import Roster / Add Member
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [directories, setDirectories] = useState<DirectorySource[]>([]);
  const [newName, setNewName] = useState("");
  const [newSubject, setNewSubject] = useState("");
  const [newDept, setNewDept] = useState("");
  const [newBatch, setNewBatch] = useState("");
  const [newDesc, setNewDesc] = useState("");
  const [newDirId, setNewDirId] = useState("");
  const [newSelectedStudentIds, setNewSelectedStudentIds] = useState<string[]>([]);
  const [creatingCls, setCreatingCls] = useState(false);

  const [showSharePicker, setShowSharePicker] = useState(false);
  const [pickerType, setPickerType] = useState<"study_material" | "question_bank_set" | "mock_test" | "exam">("study_material");
  const [pickerItems, setPickerItems] = useState<any[]>([]);
  const [pickerLoading, setPickerLoading] = useState(false);
  const [pickerNote, setPickerNote] = useState("");

  const [showAnnModal, setShowAnnModal] = useState(false);
  const [annTitle, setAnnTitle] = useState("");
  const [annBody, setAnnBody] = useState("");
  const [annPriority, setAnnPriority] = useState("important");
  const [annPin, setAnnPin] = useState(true);

  const [showAsgModal, setShowAsgModal] = useState(false);
  const [asgTitle, setAsgTitle] = useState("");
  const [asgDesc, setAsgDesc] = useState("");
  const [asgType, setAsgType] = useState("study_note");
  const [asgResourceId, setAsgResourceId] = useState("");
  const [asgDue, setAsgDue] = useState("");

  const [manualEmail, setManualEmail] = useState("");
  const [manualName, setManualName] = useState("");
  const [manualRoll, setManualRoll] = useState("");
  const [importDirId, setImportDirId] = useState("");

  const [reviewAsgId, setReviewAsgId] = useState<string | null>(null);
  const [reviewSubs, setReviewSubs] = useState<any[]>([]);
  const [joinCode, setJoinCode] = useState("");
  const [joiningCode, setJoiningCode] = useState(false);
  const [joinCodeStatus, setJoinCodeStatus] = useState<{ type: "ok" | "err"; text: string } | null>(null);

  const chatEndRef = useRef<HTMLDivElement>(null);

  const fetchClassrooms = async () => {
    if (!activeToken) return;
    setLoadingList(true);
    try {
      const res = await apiFetch(`/classrooms/?include_archived=${includeArchived ? "true" : "false"}`, { token: activeToken });
      if (res.ok) {
        const data = await res.json();
        const list = data.classrooms || [];
        setClassrooms(list);
        if (!selectedId && list.length > 0) {
          setSelectedId(list[0].id);
        }
      }
    } finally {
      setLoadingList(false);
    }
  };

  useEffect(() => {
    fetchClassrooms();
  }, [activeToken, includeArchived]);

  const loadClassroomData = async (clsId: string) => {
    if (!clsId || !activeToken) return;
    const [dRes, mRes, rRes, aRes, tRes] = await Promise.all([
      apiFetch(`/classrooms/${clsId}`, { token: activeToken }),
      apiFetch(`/classrooms/${clsId}/messages?limit=80${pinnedOnly ? "&pinned_only=true" : ""}${chatSearch.trim() ? `&search=${encodeURIComponent(chatSearch.trim())}` : ""}`, { token: activeToken }),
      apiFetch(`/classrooms/${clsId}/resources`, { token: activeToken }),
      apiFetch(`/classrooms/${clsId}/announcements`, { token: activeToken }),
      apiFetch(`/classrooms/${clsId}/assignments`, { token: activeToken }),
    ]);
    if (dRes.ok) setDetail(await dRes.json());
    if (mRes.ok) {
      const md = await mRes.json();
      setMessages(md.messages || []);
    }
    if (rRes.ok) setResources(await rRes.json());
    if (aRes.ok) setAnnouncements(await aRes.json());
    if (tRes.ok) setAssignments(await tRes.json());
    window.dispatchEvent(new CustomEvent("refresh-sidebar-stats"));
  };

  useEffect(() => {
    if (selectedId) {
      loadClassroomData(selectedId);
    }
  }, [selectedId, pinnedOnly, chatSearch]);

  // Real-time WebSocket + graceful 12s HTTP fallback
  useEffect(() => {
    if (!selectedId || !activeToken) return;
    let closed = false;
    let ws: WebSocket | null = null;
    try {
      const url = getWebSocketUrl(`/api/v1/classrooms/${selectedId}/ws?token=${encodeURIComponent(activeToken)}`);
      ws = new WebSocket(url);
      ws.onmessage = (evt) => {
        try {
          const parsed = JSON.parse(evt.data);
          if (parsed.event === "new_message" && parsed.data) {
            setMessages((prev) => (prev.some((m) => m.id === parsed.data.id) ? prev : [...prev, parsed.data]));
          } else if (parsed.event === "update_message" && parsed.data) {
            setMessages((prev) => prev.map((m) => (m.id === parsed.data.id ? parsed.data : m)));
          } else if (parsed.event === "delete_message" && parsed.data?.id) {
            setMessages((prev) => prev.filter((m) => m.id !== parsed.data.id));
          }
        } catch {}
      };
    } catch {}

    const poll = setInterval(() => {
      if (!closed && (!ws || ws.readyState !== WebSocket.OPEN)) {
        loadClassroomData(selectedId);
      }
    }, 12000);

    return () => {
      closed = true;
      clearInterval(poll);
      try {
        ws?.close();
      } catch {}
    };
  }, [selectedId, activeToken]);

  useEffect(() => {
    if (activeTab === "chat") {
      chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages.length, activeTab]);

  useEffect(() => {
    const nextTab = resolveWorkspaceTab(initialTab, initialView);
    setActiveTab(nextTab);
    if (
      initialView &&
      initialView !== "overview" &&
      typeof window !== "undefined" &&
      window.innerWidth < 1024
    ) {
      setTimeout(() => {
        workspacePanelRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 60);
    }
  }, [initialTab, initialView]);

  useEffect(() => {
    if (initialClassroomId) {
      setSelectedId(initialClassroomId);
    }
  }, [initialClassroomId]);

  useEffect(() => {
    const handleClassroomSwitchView = (e: Event) => {
      const detailObj = (e as CustomEvent<{ view?: string; tab?: string }>).detail || {};
      const nextTab = resolveWorkspaceTab(detailObj.tab, detailObj.view);
      setActiveTab(nextTab);
      if (typeof window !== "undefined") {
        if (detailObj.view && detailObj.view !== "overview" && window.innerWidth < 1024) {
          setTimeout(() => {
            workspacePanelRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
          }, 60);
        } else if (detailObj.view === "overview") {
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      }
    };
    window.addEventListener("classroom-switch-view", handleClassroomSwitchView);
    return () => window.removeEventListener("classroom-switch-view", handleClassroomSwitchView);
  }, []);

  const loadRosterSources = async () => {
    if (!activeToken || !isTeacherOrAdmin) return;
    const res = await apiFetch("/classrooms/roster-sources", { token: activeToken });
    if (res.ok) {
      const data = await res.json();
      setDirectories(Array.isArray(data) ? data : []);
    }
  };

  useEffect(() => {
    if (showCreateModal || (activeTab === "members" && detail?.is_manager)) {
      loadRosterSources();
    }
  }, [showCreateModal, activeTab, detail?.is_manager]);

  const selectedDirObj = useMemo(() => directories.find((d) => d.id === newDirId), [directories, newDirId]);

  const handleCreateClassroom = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!activeToken || !newName.trim()) return;
    setCreatingCls(true);
    try {
      const res = await apiFetch("/classrooms/", {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({
          name: newName.trim(),
          subject_name: newSubject.trim() || null,
          department_name: newDept.trim() || null,
          semester_batch: newBatch.trim() || null,
          description: newDesc.trim() || null,
          directory_id: newDirId || null,
          directory_student_ids: newDirId && newSelectedStudentIds.length > 0 ? newSelectedStudentIds : null,
        }),
      });
      if (res.ok) {
        const d = await res.json();
        setShowCreateModal(false);
        setNewName("");
        setNewSubject("");
        setNewDept("");
        setNewBatch("");
        setNewDesc("");
        setNewDirId("");
        setNewSelectedStudentIds([]);
        await fetchClassrooms();
        if (d.classroom?.id) setSelectedId(d.classroom.id);
      }
    } finally {
      setCreatingCls(false);
    }
  };

  const handleJoinByCode = async (e: React.FormEvent) => {
    e.preventDefault();
    const cleaned = joinCode.trim().toUpperCase();
    if (!activeToken || !cleaned) return;
    setJoiningCode(true);
    setJoinCodeStatus(null);
    try {
      const res = await apiFetch("/classrooms/join-by-code", {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({ code: cleaned }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setJoinCodeStatus({ type: "err", text: data.detail || "Invalid classroom or group code." });
      } else {
        setJoinCode("");
        setJoinCodeStatus({
          type: "ok",
          text: data.already_member ? `Opened ${data.name}` : `Joined ${data.name}!`,
        });
        await fetchClassrooms();
        if (data.classroom_id) setSelectedId(data.classroom_id);
      }
    } catch {
      setJoinCodeStatus({ type: "err", text: "Unable to join right now. Please try again." });
    } finally {
      setJoiningCode(false);
    }
  };

  const handleSendChat = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedId || !activeToken || (!msgText.trim() && !pendingAttach)) return;
    setSendingMsg(true);
    setChatError(null);
    try {
      const res = await apiFetch(`/classrooms/${selectedId}/messages`, {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({
          content: msgText.trim() || (pendingAttach ? `Shared attachment: ${pendingAttach.name}` : ""),
          message_type: pendingAttach ? "file" : "text",
          reply_to_message_id: replyTo?.id || null,
          attachment_url: pendingAttach?.url || null,
          attachment_name: pendingAttach?.name || null,
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setChatError(data.detail || "Message blocked by classroom settings.");
      } else {
        setMsgText("");
        setReplyTo(null);
        setPendingAttach(null);
        if (data.message) {
          setMessages((prev) => (prev.some((m) => m.id === data.message.id) ? prev : [...prev, data.message]));
        }
      }
    } finally {
      setSendingMsg(false);
    }
  };

  const handleUploadAttachment = async (file: File) => {
    if (!selectedId || !activeToken) return;
    setUploadingAttach(true);
    setChatError(null);
    try {
      const fd = new FormData();
      fd.append("file", file);
      const res = await fetch(`${getApiBase()}/api/v1/classrooms/${selectedId}/attachments/upload`, {
        method: "POST",
        headers: { Authorization: `Bearer ${activeToken}` },
        body: fd,
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setChatError(data.detail || "Attachment upload denied.");
      } else {
        setPendingAttach({ url: data.attachment_url, name: data.attachment_name });
      }
    } finally {
      setUploadingAttach(false);
    }
  };

  const openResourcePicker = async (type: "study_material" | "question_bank_set" | "mock_test" | "exam") => {
    setPickerType(type);
    setShowSharePicker(true);
    setPickerLoading(true);
    try {
      let url = "/study-materials/?limit=60";
      if (type === "question_bank_set") url = "/kb/question-bank-sets?limit=50";
      if (type === "mock_test") url = "/mock-tests/?limit=50";
      if (type === "exam") url = "/exams/";
      const res = await apiFetch(url, { token: activeToken || undefined });
      if (res.ok) {
        const d = await res.json();
        setPickerItems(Array.isArray(d) ? d : d.items || d.tests || d.exams || []);
      }
    } finally {
      setPickerLoading(false);
    }
  };

  const handleSharePickedItem = async (item: any) => {
    if (!selectedId || !activeToken) return;
    const res = await apiFetch(`/classrooms/${selectedId}/resources/share`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({
        resource_type: pickerType,
        resource_id: item.id,
        note: pickerNote.trim() || null,
        post_to_chat: true,
        is_pinned: false,
      }),
    });
    if (res.ok) {
      setShowSharePicker(false);
      setPickerNote("");
      loadClassroomData(selectedId);
    }
  };

  const handleToggleReact = async (msgId: string, emoji: string) => {
    if (!selectedId || !activeToken) return;
    await apiFetch(`/classrooms/${selectedId}/messages/${msgId}/react`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ emoji }),
    });
    loadClassroomData(selectedId);
  };

  const handlePinMsg = async (msgId: string) => {
    if (!selectedId || !activeToken) return;
    await apiFetch(`/classrooms/${selectedId}/messages/${msgId}/pin`, { method: "POST", token: activeToken });
    loadClassroomData(selectedId);
  };

  const handleDeleteMsg = async (msgId: string) => {
    if (!selectedId || !activeToken) return;
    await apiFetch(`/classrooms/${selectedId}/messages/${msgId}`, { method: "DELETE", token: activeToken });
    setMessages((prev) => prev.filter((m) => m.id !== msgId));
  };

  const handleReportMsg = async (msgId: string) => {
    if (!selectedId || !activeToken) return;
    const reason = window.prompt("Report reason for moderation review:", "Inappropriate or off-topic message");
    if (!reason) return;
    await apiFetch(`/classrooms/${selectedId}/messages/${msgId}/report`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ reason }),
    });
    alert("Message reported to platform administrators.");
  };

  const handleCreateAnnouncement = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedId || !activeToken) return;
    const res = await apiFetch(`/classrooms/${selectedId}/announcements`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ title: annTitle, body: annBody, priority: annPriority, is_pinned: annPin, post_to_chat: true }),
    });
    if (res.ok) {
      setShowAnnModal(false);
      setAnnTitle("");
      setAnnBody("");
      loadClassroomData(selectedId);
    }
  };

  const handleCreateAssignment = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedId || !activeToken) return;
    const res = await apiFetch(`/classrooms/${selectedId}/assignments`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({
        title: asgTitle,
        instructions: asgDesc,
        task_type: asgType,
        linked_resource_id: asgResourceId.trim() || null,
        due_at: asgDue ? new Date(asgDue).toISOString() : null,
      }),
    });
    if (res.ok) {
      setShowAsgModal(false);
      setAsgTitle("");
      setAsgDesc("");
      setAsgResourceId("");
      setAsgDue("");
      loadClassroomData(selectedId);
    }
  };

  const handleMarkAssignmentComplete = async (asgId: string) => {
    if (!selectedId || !activeToken) return;
    const notes = window.prompt("Optional completion note or reflection for your teacher:", "Completed assigned review & practice.");
    if (notes === null) return;
    const res = await apiFetch(`/classrooms/${selectedId}/assignments/${asgId}/submit`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ status: "completed", response_text: notes }),
    });
    if (res.ok) loadClassroomData(selectedId);
  };

  const openAssignmentReview = async (asgId: string) => {
    if (!selectedId || !activeToken) return;
    setReviewAsgId(asgId);
    const res = await apiFetch(`/classrooms/${selectedId}/assignments/${asgId}/submissions`, { token: activeToken });
    if (res.ok) setReviewSubs(await res.json());
  };

  const handleScoreSubmission = async (asgId: string, subId: string) => {
    if (!selectedId || !activeToken) return;
    const scStr = window.prompt("Enter score (out of 100):", "100");
    if (scStr === null) return;
    const fb = window.prompt("Enter feedback for student:", "Well done!") || "";
    const res = await apiFetch(`/classrooms/${selectedId}/assignments/${asgId}/submissions/${subId}/review`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ score: Number(scStr) || 0, teacher_feedback: fb, status: "reviewed" }),
    });
    if (res.ok) openAssignmentReview(asgId);
  };

  const handleManualAddMember = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedId || !activeToken || !manualEmail.trim()) return;
    const res = await apiFetch(`/classrooms/${selectedId}/members/manual`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ email: manualEmail.trim(), name: manualName.trim() || null, roll_number: manualRoll.trim() || null }),
    });
    if (res.ok) {
      setManualEmail("");
      setManualName("");
      setManualRoll("");
      loadClassroomData(selectedId);
    } else {
      const err = await res.json().catch(() => ({}));
      alert(err.detail || "Could not add member.");
    }
  };

  const handleImportDirectoryIntoExisting = async () => {
    if (!selectedId || !activeToken || !importDirId) return;
    const res = await apiFetch(`/classrooms/${selectedId}/members/import-directory`, {
      method: "POST",
      token: activeToken,
      body: JSON.stringify({ directory_id: importDirId }),
    });
    if (res.ok) {
      setImportDirId("");
      loadClassroomData(selectedId);
    }
  };

  const handleUpdateSetting = async (patch: Record<string, any>) => {
    if (!selectedId || !activeToken) return;
    const res = await apiFetch(`/classrooms/${selectedId}`, {
      method: "PATCH",
      token: activeToken,
      body: JSON.stringify(patch),
    });
    if (res.ok) {
      loadClassroomData(selectedId);
      fetchClassrooms();
    }
  };

  const visibleResources = useMemo(
    () => (resourceFilter === "all" ? resources : resources.filter((r) => r.resource_type === resourceFilter)),
    [resources, resourceFilter]
  );

  const studentBlockedFromChat =
    detail && !detail.is_manager && (detail.chat_mode === "announcements_only" || detail.chat_mode === "read_only");

  return (
    <div className="max-w-7xl mx-auto p-3 sm:p-5 space-y-4">
      {/* Header Banner */}
      <div className="rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950 to-blue-950 text-white p-4 sm:p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 shadow-md">
        <div>
          <div className="flex items-center gap-2 text-blue-300 text-[11px] font-bold uppercase tracking-wider">
            <Users className="w-3.5 h-3.5" />
            <span>Community &amp; Classroom Ecosystem</span>
          </div>
          <h1 className="text-lg sm:text-2xl font-black tracking-tight mt-0.5">
            My Classrooms &amp; Study Groups
          </h1>
          <p className="text-xs text-slate-300 mt-0.5">
            Collaborate with teachers &amp; classmates, discuss doubts live, share Study Notes, Question Banks &amp; Mock Tests.
          </p>
        </div>
        {isTeacherOrAdmin && (
          <button
            type="button"
            onClick={() => setShowCreateModal(true)}
            className="px-4 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-extrabold flex items-center gap-2 shadow-lg cursor-pointer shrink-0"
          >
            <Plus className="w-4 h-4" />
            <span>Create Classroom</span>
          </button>
        )}
      </div>

      {/* Two-Column Interactive Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
        {/* LEFT COLUMN: CLASSROOM ROSTER */}
        <div className="lg:col-span-4 xl:col-span-3 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-3 space-y-3">
          <div className="flex items-center justify-between px-1">
            <h2 className="text-xs font-extrabold uppercase tracking-wider text-slate-500">
              Groups &amp; Classrooms ({classrooms.length})
            </h2>
            {isTeacherOrAdmin && (
              <label className="text-[11px] text-slate-500 flex items-center gap-1 cursor-pointer">
                <input type="checkbox" checked={includeArchived} onChange={(e) => setIncludeArchived(e.target.checked)} />
                Archived
              </label>
            )}
          </div>

          <form onSubmit={handleJoinByCode} className="space-y-1.5 px-0.5">
            <div className="flex items-center gap-1.5">
              <input
                type="text"
                value={joinCode}
                onChange={(e) => setJoinCode(e.target.value.toUpperCase())}
                placeholder="Join by Code (OPEN-PLACE / CLS-...)"
                className="flex-1 min-w-0 px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-slate-800/80 border border-slate-200 dark:border-slate-700 text-[11px] font-mono text-slate-800 dark:text-slate-100 placeholder:font-sans placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500/30"
              />
              <button
                type="submit"
                disabled={joiningCode || !joinCode.trim()}
                className="px-2.5 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white text-[11px] font-bold shrink-0 cursor-pointer transition-colors"
              >
                {joiningCode ? "..." : "Join"}
              </button>
            </div>
            {joinCodeStatus && (
              <p className={`text-[10px] font-semibold px-1 ${joinCodeStatus.type === "ok" ? "text-emerald-600 dark:text-emerald-400" : "text-rose-600 dark:text-rose-400"}`}>
                {joinCodeStatus.text}
              </p>
            )}
          </form>

          {loadingList ? (
            <div className="py-10 flex justify-center text-slate-400">
              <Loader2 className="w-5 h-5 animate-spin" />
            </div>
          ) : classrooms.length === 0 ? (
            <div className="p-4 text-center rounded-xl bg-slate-50 dark:bg-slate-800/60 text-xs text-slate-500 space-y-2">
              <Users className="w-6 h-6 mx-auto text-slate-400" />
              <p>{isTeacherOrAdmin ? "Create a classroom from your Student Directory or join a group by code above." : "Join an open discussion group or enter your teacher's classroom code above."}</p>
            </div>
          ) : (
            <div className="space-y-1.5 max-h-[65vh] overflow-y-auto pr-1">
              {classrooms.map((c) => {
                const active = c.id === selectedId;
                const isOpenGroup = c.code?.startsWith("OPEN-");
                return (
                  <button
                    key={c.id}
                    type="button"
                    onClick={() => setSelectedId(c.id)}
                    className={`w-full text-left p-3 rounded-xl border transition-all cursor-pointer ${
                      active
                        ? "bg-blue-50/90 dark:bg-blue-950/50 border-blue-300 dark:border-blue-800 shadow-2xs"
                        : "border-transparent hover:bg-slate-50 dark:hover:bg-slate-800/50"
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-xs font-extrabold text-slate-900 dark:text-white truncate">{c.name}</span>
                      {c.unread_count > 0 && (
                        <span className="px-1.5 py-0.5 rounded-full bg-blue-600 text-white text-[10px] font-extrabold shrink-0">
                          {c.unread_count}
                        </span>
                      )}
                    </div>
                    <div className="text-[11px] text-slate-500 flex items-center justify-between gap-1.5 mt-1">
                      <span className="truncate">{c.member_count} members · {c.code}</span>
                      <div className="flex items-center gap-1 shrink-0">
                        <span
                          className={`px-1.5 py-0.5 rounded-full text-[9px] font-bold uppercase tracking-wide ${
                            isOpenGroup
                              ? "bg-emerald-100 text-emerald-700 dark:bg-emerald-950/70 dark:text-emerald-300"
                              : "bg-indigo-100 text-indigo-700 dark:bg-indigo-950/70 dark:text-indigo-300"
                          }`}
                        >
                          {isOpenGroup ? "Discussion Group" : "Classroom"}
                        </span>
                        {c.is_archived && <span className="text-amber-600 font-bold">Archived</span>}
                      </div>
                    </div>
                    {c.latest_message_preview && (
                      <p className="text-[11px] text-slate-400 truncate mt-1">{c.latest_message_preview}</p>
                    )}
                  </button>
                );
              })}
            </div>
          )}
        </div>

        {/* RIGHT COLUMN: SELECTED CLASSROOM WORKSPACE */}
        <div
          id="classroom-workspace-panel"
          ref={workspacePanelRef}
          className="lg:col-span-8 xl:col-span-9 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden shadow-xs scroll-mt-16"
        >
          {!detail ? (
            <div className="py-24 text-center text-slate-400 text-sm">
              Select a Classroom on the left to open Chat, Materials, Announcements &amp; Assignments.
            </div>
          ) : (
            <>
              {/* Classroom Top Header */}
              <div className="p-4 sm:p-5 border-b border-slate-200 dark:border-slate-800 bg-slate-50/60 dark:bg-slate-950/40 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div>
                  <div className="flex flex-wrap items-center gap-2">
                    <h2 className="text-base sm:text-xl font-black text-slate-900 dark:text-white">{detail.name}</h2>
                    <span className="px-2 py-0.5 rounded-md bg-slate-200/80 dark:bg-slate-800 text-[10px] font-mono font-bold text-slate-700 dark:text-slate-300">
                      {detail.code}
                    </span>
                    {detail.chat_mode === "announcements_only" && (
                      <span className="px-2 py-0.5 rounded-full bg-amber-100 text-amber-800 dark:bg-amber-950/70 dark:text-amber-300 text-[10px] font-bold">
                        Announcements Only
                      </span>
                    )}
                  </div>
                  <p className="text-xs text-slate-500 mt-0.5">
                    {detail.member_count} Members · Teacher: {detail.teacher_name}
                    {detail.subject_name ? ` · ${detail.subject_name}` : ""}
                    {detail.semester_batch ? ` · ${detail.semester_batch}` : ""}
                  </p>
                </div>

                {detail.is_manager && (
                  <div className="flex flex-wrap items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => openResourcePicker("study_material")}
                      className="px-2.5 py-1.5 rounded-lg bg-purple-50 dark:bg-purple-950/60 text-purple-700 dark:text-purple-300 text-[11px] font-bold hover:bg-purple-100 cursor-pointer"
                    >
                      + Share Notes
                    </button>
                    <button
                      type="button"
                      onClick={() => openResourcePicker("question_bank_set")}
                      className="px-2.5 py-1.5 rounded-lg bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300 text-[11px] font-bold hover:bg-indigo-100 cursor-pointer"
                    >
                      + Share QB Set
                    </button>
                    <button
                      type="button"
                      onClick={() => openResourcePicker("mock_test")}
                      className="px-2.5 py-1.5 rounded-lg bg-blue-50 dark:bg-blue-950/60 text-blue-700 dark:text-blue-300 text-[11px] font-bold hover:bg-blue-100 cursor-pointer"
                    >
                      + Share Mock Test
                    </button>
                  </div>
                )}
              </div>

              {/* Navigation Tabs */}
              <div className="flex items-center gap-1 px-4 pt-2 border-b border-slate-200 dark:border-slate-800 overflow-x-auto">
                {[
                  { id: "chat", label: "Chat", icon: MessageSquare },
                  { id: "materials", label: `Materials (${resources.length})`, icon: FolderOpen },
                  { id: "announcements", label: `Announcements (${announcements.length})`, icon: Megaphone },
                  { id: "assignments", label: `Tasks (${assignments.length})`, icon: ClipboardList },
                  { id: "members", label: `Members (${detail.member_count})`, icon: Users },
                  { id: "overview", label: "Overview", icon: Sparkles },
                ].map((t) => {
                  const Icon = t.icon;
                  const on = activeTab === t.id;
                  return (
                    <button
                      key={t.id}
                      type="button"
                      onClick={() => {
                        setActiveTab(t.id);
                        if (typeof window !== "undefined" && window.location.pathname === "/dashboard/classrooms") {
                          const viewMap: Record<string, string> = {
                            overview: "overview",
                            chat: "chats",
                            announcements: "announcements",
                            assignments: "assignments",
                            materials: "materials",
                          };
                          const mappedView = viewMap[t.id];
                          if (mappedView) {
                            const url = mappedView === "overview" ? "/dashboard/classrooms" : `/dashboard/classrooms?view=${mappedView}`;
                            window.history.replaceState(null, "", url);
                            window.dispatchEvent(new CustomEvent("classroom-sync-sidebar", { detail: { view: mappedView } }));
                          }
                        }
                      }}
                      className={`px-3 py-2.5 text-xs font-bold border-b-2 transition-colors flex items-center gap-1.5 whitespace-nowrap cursor-pointer ${
                        on
                          ? "border-blue-600 text-blue-600 dark:text-blue-400"
                          : "border-transparent text-slate-500 hover:text-slate-800 dark:hover:text-slate-200"
                      }`}
                    >
                      <Icon className="w-3.5 h-3.5" />
                      <span>{t.label}</span>
                    </button>
                  );
                })}
              </div>

              {/* TAB 1: CHAT */}
              {activeTab === "chat" && (
                <div className="flex flex-col h-[560px]">
                  <div className="px-4 py-2 border-b border-slate-100 dark:border-slate-800 flex flex-wrap items-center justify-between gap-2 bg-slate-50/40 dark:bg-slate-950/30">
                    <div className="relative flex-1 min-w-[180px]">
                      <Search className="w-3.5 h-3.5 text-slate-400 absolute left-2.5 top-2.5" />
                      <input
                        value={chatSearch}
                        onChange={(e) => setChatSearch(e.target.value)}
                        placeholder="Search classroom messages..."
                        className="w-full pl-8 pr-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs"
                      />
                    </div>
                    <button
                      type="button"
                      onClick={() => setPinnedOnly(!pinnedOnly)}
                      className={`px-2.5 py-1.5 rounded-lg text-[11px] font-bold flex items-center gap-1 cursor-pointer ${
                        pinnedOnly ? "bg-amber-100 text-amber-800" : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300"
                      }`}
                    >
                      <Pin className="w-3 h-3" /> Pinned Only
                    </button>
                  </div>

                  <div className="flex-1 overflow-y-auto p-4 space-y-3">
                    {messages.map((m) => (
                      <div
                        key={m.id}
                        className={`rounded-2xl p-3 border ${
                          m.message_type === "system"
                            ? "bg-slate-50 dark:bg-slate-800/40 border-slate-200/70 dark:border-slate-800 text-center text-xs text-slate-500"
                            : m.is_pinned
                            ? "bg-amber-50/40 dark:bg-amber-950/20 border-amber-200 dark:border-amber-800/60"
                            : "bg-slate-50/60 dark:bg-slate-800/50 border-slate-200/80 dark:border-slate-800"
                        }`}
                      >
                        {m.message_type !== "system" && (
                          <div className="flex items-center justify-between gap-2 mb-1">
                            <div className="flex items-center gap-2">
                              <span className="text-xs font-extrabold text-slate-900 dark:text-white">{m.sender_name}</span>
                              <span className={`px-1.5 py-0.2 rounded text-[9px] font-bold uppercase ${
                                m.sender_role === "teacher" || m.sender_role === "super_admin"
                                  ? "bg-blue-100 text-blue-700 dark:bg-blue-950 dark:text-blue-300"
                                  : "bg-slate-200 text-slate-700 dark:bg-slate-700 dark:text-slate-200"
                              }`}>
                                {m.sender_role}
                              </span>
                              {m.is_pinned && <Pin className="w-3 h-3 text-amber-500" />}
                              <span className="text-[10px] text-slate-400">
                                {m.created_at ? new Date(m.created_at).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : ""}
                              </span>
                            </div>
                            <div className="flex items-center gap-1 text-slate-400">
                              <button type="button" onClick={() => setReplyTo(m)} title="Reply" className="p-1 hover:text-blue-600 cursor-pointer">
                                <Reply className="w-3 h-3" />
                              </button>
                              <button type="button" onClick={() => handleToggleReact(m.id, "👍")} title="Thumbs Up" className="px-1 text-[11px] hover:text-blue-600 cursor-pointer">
                                👍
                              </button>
                              {detail.is_manager && (
                                <button type="button" onClick={() => handlePinMsg(m.id)} title="Pin/Unpin" className="p-1 hover:text-amber-600 cursor-pointer">
                                  <Pin className="w-3 h-3" />
                                </button>
                              )}
                              {detail.is_manager && (
                                <button type="button" onClick={() => handleDeleteMsg(m.id)} title="Delete" className="p-1 hover:text-rose-600 cursor-pointer">
                                  <Trash2 className="w-3 h-3" />
                                </button>
                              )}
                              <button type="button" onClick={() => handleReportMsg(m.id)} title="Report" className="p-1 hover:text-rose-500 cursor-pointer">
                                <Flag className="w-3 h-3" />
                              </button>
                            </div>
                          </div>
                        )}

                        {m.reply_to && (
                          <div className="mb-1.5 pl-2 border-l-2 border-blue-400 text-[11px] text-slate-500">
                            <strong>{m.reply_to.sender_name}:</strong> {m.reply_to.content}
                          </div>
                        )}

                        <p className="text-xs sm:text-sm text-slate-800 dark:text-slate-100 whitespace-pre-wrap leading-relaxed">
                          {m.content}
                        </p>

                        {m.attachment_url && (
                          <a
                            href={`${getApiBase()}${m.attachment_url}?token=${encodeURIComponent(activeToken || "")}`}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-1.5 mt-2 px-3 py-1.5 rounded-lg bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-xs font-bold text-blue-600"
                          >
                            <Paperclip className="w-3.5 h-3.5" />
                            <span>{m.attachment_name || "Attachment"}</span>
                          </a>
                        )}

                        {m.resource_live && (
                          <RichResourceCard
                            resource={m.resource_live as LiveResourceInfo}
                            fallbackTitle={m.content}
                            token={activeToken}
                          />
                        )}

                        {Array.isArray(m.reactions) && m.reactions.length > 0 && (
                          <div className="flex flex-wrap gap-1.5 mt-2">
                            {m.reactions.map((rx: any) => (
                              <button
                                key={rx.emoji}
                                type="button"
                                onClick={() => handleToggleReact(m.id, rx.emoji)}
                                className={`px-2 py-0.5 rounded-full text-[11px] font-bold border cursor-pointer ${
                                  rx.reacted_by_me
                                    ? "bg-blue-50 border-blue-300 text-blue-700"
                                    : "bg-white dark:bg-slate-900 border-slate-200 dark:border-slate-700"
                                }`}
                              >
                                {rx.emoji} {rx.count}
                              </button>
                            ))}
                          </div>
                        )}
                      </div>
                    ))}
                    <div ref={chatEndRef} />
                  </div>

                  {/* Composer */}
                  <div className="p-3 border-t border-slate-200 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-950/60 space-y-2">
                    {chatError && <p className="text-xs font-semibold text-rose-600">{chatError}</p>}
                    {replyTo && (
                      <div className="flex items-center justify-between px-3 py-1.5 rounded-lg bg-blue-50 dark:bg-blue-950/50 text-xs text-blue-700 dark:text-blue-300">
                        <span className="truncate">Replying to <strong>{replyTo.sender_name}</strong>: {replyTo.content}</span>
                        <button type="button" onClick={() => setReplyTo(null)} className="cursor-pointer"><X className="w-3.5 h-3.5" /></button>
                      </div>
                    )}
                    {pendingAttach && (
                      <div className="flex items-center justify-between px-3 py-1.5 rounded-lg bg-emerald-50 dark:bg-emerald-950/50 text-xs text-emerald-700 dark:text-emerald-300">
                        <span className="truncate">Attached: {pendingAttach.name}</span>
                        <button type="button" onClick={() => setPendingAttach(null)} className="cursor-pointer"><X className="w-3.5 h-3.5" /></button>
                      </div>
                    )}

                    {studentBlockedFromChat ? (
                      <div className="py-2 px-3 rounded-xl bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-300 text-xs font-semibold text-center">
                        This classroom is set to {detail.chat_mode === "read_only" ? "Read-Only" : "Teacher Announcements Only"}.
                      </div>
                    ) : (
                      <form onSubmit={handleSendChat} className="flex items-center gap-2">
                        {(detail.is_manager || detail.allow_student_attachments) && (
                          <label className="p-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 hover:bg-slate-100 cursor-pointer shrink-0" title="Attach file">
                            {uploadingAttach ? <Loader2 className="w-4 h-4 animate-spin text-blue-600" /> : <Paperclip className="w-4 h-4 text-slate-600 dark:text-slate-300" />}
                            <input
                              type="file"
                              className="hidden"
                              onChange={(e) => {
                                const f = e.target.files?.[0];
                                if (f) handleUploadAttachment(f);
                              }}
                            />
                          </label>
                        )}
                        <input
                          value={msgText}
                          onChange={(e) => setMsgText(e.target.value)}
                          placeholder="Write a message to your classroom..."
                          className="flex-1 px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs sm:text-sm"
                        />
                        <button
                          type="submit"
                          disabled={sendingMsg}
                          className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer disabled:opacity-60"
                        >
                          {sendingMsg ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Send className="w-3.5 h-3.5" />}
                          <span className="hidden sm:inline">Send</span>
                        </button>
                      </form>
                    )}
                  </div>
                </div>
              )}

              {/* TAB 2: MATERIALS / SHARED RESOURCES */}
              {activeTab === "materials" && (
                <div className="p-4 sm:p-5 space-y-4">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex flex-wrap gap-1.5">
                      {[
                        { id: "all", label: "All Resources" },
                        { id: "study_material", label: "Study Notes" },
                        { id: "question_bank_set", label: "Question Bank" },
                        { id: "mock_test", label: "Mock Tests" },
                        { id: "exam", label: "Assessments" },
                      ].map((f) => (
                        <button
                          key={f.id}
                          type="button"
                          onClick={() => setResourceFilter(f.id)}
                          className={`px-3 py-1.5 rounded-lg text-xs font-bold cursor-pointer ${
                            resourceFilter === f.id
                              ? "bg-blue-600 text-white"
                              : "bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300"
                          }`}
                        >
                          {f.label}
                        </button>
                      ))}
                    </div>
                  </div>

                  {visibleResources.length === 0 ? (
                    <div className="py-12 text-center text-xs text-slate-400">No shared resources in this filter yet.</div>
                  ) : (
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                      {visibleResources.map((r) => (
                        <div key={r.id} className="rounded-xl border border-slate-200 dark:border-slate-800 p-3 bg-slate-50/50 dark:bg-slate-950/30">
                          <div className="flex items-center justify-between text-[11px] text-slate-400 mb-1">
                            <span>Shared by {r.shared_by_name}</span>
                            {r.is_pinned && <span className="text-amber-600 font-bold">Pinned</span>}
                          </div>
                          {r.note && <p className="text-xs text-slate-600 dark:text-slate-300 mb-1">{r.note}</p>}
                          <RichResourceCard resource={r.live} fallbackTitle={r.title} token={activeToken} />
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {/* TAB 3: ANNOUNCEMENTS */}
              {activeTab === "announcements" && (
                <div className="p-4 sm:p-5 space-y-4">
                  <div className="flex items-center justify-between">
                    <h3 className="text-sm font-bold text-slate-900 dark:text-white">Classroom Announcements</h3>
                    {detail.is_manager && (
                      <button
                        type="button"
                        onClick={() => setShowAnnModal(true)}
                        className="px-3 py-1.5 rounded-lg bg-blue-600 text-white text-xs font-bold flex items-center gap-1 cursor-pointer"
                      >
                        <Megaphone className="w-3.5 h-3.5" /> Post Announcement
                      </button>
                    )}
                  </div>
                  {announcements.length === 0 ? (
                    <p className="py-10 text-center text-xs text-slate-400">No announcements posted yet.</p>
                  ) : (
                    <div className="space-y-3">
                      {announcements.map((a) => (
                        <div key={a.id} className="rounded-xl border border-slate-200 dark:border-slate-800 p-4 space-y-1.5">
                          <div className="flex items-center justify-between gap-2">
                            <span className="text-sm font-bold text-slate-900 dark:text-white">{a.title}</span>
                            <span className={`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase ${
                              a.priority === "urgent" ? "bg-rose-100 text-rose-700" : a.priority === "important" ? "bg-amber-100 text-amber-800" : "bg-blue-100 text-blue-700"
                            }`}>
                              {a.priority}
                            </span>
                          </div>
                          <p className="text-xs text-slate-600 dark:text-slate-300 whitespace-pre-wrap">{a.body}</p>
                          <p className="text-[10px] text-slate-400">Posted by {a.author_name} · {a.created_at ? new Date(a.created_at).toLocaleString() : ""}</p>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {/* TAB 4: ASSIGNMENTS / TASKS */}
              {activeTab === "assignments" && (
                <div className="p-4 sm:p-5 space-y-4">
                  <div className="flex items-center justify-between">
                    <h3 className="text-sm font-bold text-slate-900 dark:text-white">Assigned Tasks &amp; Submissions</h3>
                    {detail.is_manager && (
                      <button
                        type="button"
                        onClick={() => setShowAsgModal(true)}
                        className="px-3 py-1.5 rounded-lg bg-emerald-600 text-white text-xs font-bold flex items-center gap-1 cursor-pointer"
                      >
                        <Plus className="w-3.5 h-3.5" /> Assign Task
                      </button>
                    )}
                  </div>
                  {assignments.length === 0 ? (
                    <p className="py-10 text-center text-xs text-slate-400">No assignments assigned yet.</p>
                  ) : (
                    <div className="space-y-3">
                      {assignments.map((asg) => (
                        <div key={asg.id} className="rounded-xl border border-slate-200 dark:border-slate-800 p-4 space-y-2">
                          <div className="flex flex-wrap items-center justify-between gap-2">
                            <div>
                              <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">
                                {asg.task_type.replace("_", " ")}
                              </span>
                              <h4 className="text-sm font-bold text-slate-900 dark:text-white mt-1">{asg.title}</h4>
                            </div>
                            <div className="text-right text-[11px] text-slate-500">
                              {asg.due_at && (
                                <div className="flex items-center gap-1 text-amber-600 font-semibold">
                                  <CalendarClock className="w-3.5 h-3.5" />
                                  Due {new Date(asg.due_at).toLocaleDateString()}
                                </div>
                              )}
                              <div>{asg.completed_count}/{asg.total_students} completed</div>
                            </div>
                          </div>
                          {asg.instructions && <p className="text-xs text-slate-600 dark:text-slate-300">{asg.instructions}</p>}
                          {asg.linked_resource && <RichResourceCard resource={asg.linked_resource} fallbackTitle={asg.title} token={activeToken} />}

                          <div className="pt-2 flex flex-wrap items-center justify-between gap-2 border-t border-slate-100 dark:border-slate-800">
                            {asg.my_submission ? (
                              <span className="text-xs font-bold text-emerald-600 flex items-center gap-1">
                                <CheckCircle2 className="w-4 h-4" />
                                Status: {asg.my_submission.status}
                                {asg.my_submission.score !== null && asg.my_submission.score !== undefined ? ` · Score: ${asg.my_submission.score}/${asg.max_points}` : ""}
                              </span>
                            ) : (
                              <span className="text-xs text-slate-400">Not submitted yet</span>
                            )}
                            <div className="flex items-center gap-2">
                              {!detail.is_manager && (
                                <button
                                  type="button"
                                  onClick={() => handleMarkAssignmentComplete(asg.id)}
                                  className="px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold cursor-pointer"
                                >
                                  {asg.my_submission ? "Update Submission" : "Mark Complete"}
                                </button>
                              )}
                              {detail.is_manager && (
                                <button
                                  type="button"
                                  onClick={() => openAssignmentReview(asg.id)}
                                  className="px-3 py-1.5 rounded-lg bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 text-xs font-bold cursor-pointer"
                                >
                                  Review Submissions ({asg.completed_count})
                                </button>
                              )}
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {/* TAB 5: MEMBERS & TEACHER CONTROLS */}
              {activeTab === "members" && (
                <div className="p-4 sm:p-5 space-y-5">
                  {detail.is_manager && (
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                      {/* Import from existing Student Directory */}
                      <div className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2.5 bg-slate-50/50 dark:bg-slate-950/30">
                        <h4 className="text-xs font-extrabold uppercase text-slate-600 dark:text-slate-300 flex items-center gap-1.5">
                          <Users className="w-3.5 h-3.5 text-blue-600" />
                          Sync from Student Directory
                        </h4>
                        <select
                          value={importDirId}
                          onChange={(e) => setImportDirId(e.target.value)}
                          className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs"
                        >
                          <option value="">Choose a Student Directory...</option>
                          {directories.map((d) => (
                            <option key={d.id} value={d.id}>
                              {d.name} ({d.student_count} students)
                            </option>
                          ))}
                        </select>
                        <button
                          type="button"
                          onClick={handleImportDirectoryIntoExisting}
                          disabled={!importDirId}
                          className="w-full py-2 rounded-lg bg-blue-600 text-white text-xs font-bold disabled:opacity-50 cursor-pointer"
                        >
                          Import Selected Directory Roster
                        </button>
                      </div>

                      {/* Manual Add Student / Co-teacher */}
                      <form onSubmit={handleManualAddMember} className="p-3.5 rounded-xl border border-slate-200 dark:border-slate-800 space-y-2 bg-slate-50/50 dark:bg-slate-950/30">
                        <h4 className="text-xs font-extrabold uppercase text-slate-600 dark:text-slate-300 flex items-center gap-1.5">
                          <UserPlus className="w-3.5 h-3.5 text-emerald-600" />
                          Add Member by Email
                        </h4>
                        <div className="grid grid-cols-2 gap-2">
                          <input value={manualEmail} onChange={(e) => setManualEmail(e.target.value)} placeholder="student@email.com" required className="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs" />
                          <input value={manualName} onChange={(e) => setManualName(e.target.value)} placeholder="Full Name" className="px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs" />
                        </div>
                        <button type="submit" className="w-full py-2 rounded-lg bg-emerald-600 text-white text-xs font-bold cursor-pointer">
                          Add Member
                        </button>
                      </form>
                    </div>
                  )}

                  {/* Member Table */}
                  <div className="divide-y divide-slate-100 dark:divide-slate-800 border border-slate-200 dark:border-slate-800 rounded-xl overflow-hidden">
                    {(detail.members || []).map((mem: any) => (
                      <div key={mem.id} className="px-4 py-2.5 flex items-center justify-between gap-2 text-xs">
                        <div>
                          <div className="font-bold text-slate-900 dark:text-white flex items-center gap-2">
                            <span>{mem.name}</span>
                            <span className="px-1.5 py-0.2 rounded text-[9px] font-bold uppercase bg-slate-100 dark:bg-slate-800">
                              {mem.role_in_classroom}
                            </span>
                            {mem.invite_status === "pending_signup" && (
                              <span className="px-1.5 py-0.2 rounded text-[9px] font-bold bg-amber-100 text-amber-800">Pending Signup</span>
                            )}
                          </div>
                          <div className="text-[11px] text-slate-400">{mem.email || "No email"} {mem.roll_number ? `· Roll ${mem.roll_number}` : ""}</div>
                        </div>
                        {detail.is_manager && mem.user_id !== detail.teacher_id && (
                          <button
                            type="button"
                            onClick={async () => {
                              await apiFetch(`/classrooms/${selectedId}/members/${mem.id}`, { method: "DELETE", token: activeToken || undefined });
                              loadClassroomData(selectedId);
                            }}
                            className="text-rose-500 hover:text-rose-700 text-[11px] font-bold cursor-pointer"
                          >
                            Remove
                          </button>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* TAB 6: OVERVIEW & PERMISSIONS */}
              {activeTab === "overview" && (
                <div className="p-4 sm:p-5 space-y-4">
                  <div className="rounded-xl border border-slate-200 dark:border-slate-800 p-4 space-y-2 text-xs">
                    <h4 className="font-bold text-slate-900 dark:text-white">About This {detail.code?.startsWith("OPEN-") ? "Discussion Group" : "Classroom"}</h4>
                    <p className="text-slate-600 dark:text-slate-300">{detail.description || "Teacher-managed academic study & assessment collaboration group."}</p>
                    <p className="text-slate-500">Join / Reference Code: <strong className="font-mono text-slate-900 dark:text-white">{detail.code}</strong></p>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <button
                      type="button"
                      onClick={() => setActiveTab("chat")}
                      className="text-left p-3.5 rounded-xl border border-sky-200/80 dark:border-sky-900/60 bg-sky-50/60 dark:bg-sky-950/30 hover:bg-sky-100/70 dark:hover:bg-sky-950/50 transition-colors cursor-pointer space-y-1"
                    >
                      <div className="flex items-center justify-between text-xs font-extrabold text-sky-700 dark:text-sky-300">
                        <span className="flex items-center gap-1.5"><MessageSquare className="w-4 h-4" /> Group Chat</span>
                        <span>{messages.length} msgs</span>
                      </div>
                      <p className="text-[11px] text-slate-500 dark:text-slate-400">Open live discussion, replies &amp; doubt solving</p>
                    </button>

                    <button
                      type="button"
                      onClick={() => setActiveTab("announcements")}
                      className="text-left p-3.5 rounded-xl border border-amber-200/80 dark:border-amber-900/60 bg-amber-50/60 dark:bg-amber-950/30 hover:bg-amber-100/70 dark:hover:bg-amber-950/50 transition-colors cursor-pointer space-y-1"
                    >
                      <div className="flex items-center justify-between text-xs font-extrabold text-amber-700 dark:text-amber-300">
                        <span className="flex items-center gap-1.5"><Megaphone className="w-4 h-4" /> Announcements</span>
                        <span>{announcements.length} posts</span>
                      </div>
                      <p className="text-[11px] text-slate-500 dark:text-slate-400">View pinned notices &amp; exam updates</p>
                    </button>

                    <button
                      type="button"
                      onClick={() => setActiveTab("assignments")}
                      className="text-left p-3.5 rounded-xl border border-emerald-200/80 dark:border-emerald-900/60 bg-emerald-50/60 dark:bg-emerald-950/30 hover:bg-emerald-100/70 dark:hover:bg-emerald-950/50 transition-colors cursor-pointer space-y-1"
                    >
                      <div className="flex items-center justify-between text-xs font-extrabold text-emerald-700 dark:text-emerald-300">
                        <span className="flex items-center gap-1.5"><ClipboardList className="w-4 h-4" /> Assignments &amp; Tasks</span>
                        <span>{assignments.length} tasks</span>
                      </div>
                      <p className="text-[11px] text-slate-500 dark:text-slate-400">Submit work &amp; inspect task deadlines</p>
                    </button>

                    <button
                      type="button"
                      onClick={() => setActiveTab("materials")}
                      className="text-left p-3.5 rounded-xl border border-purple-200/80 dark:border-purple-900/60 bg-purple-50/60 dark:bg-purple-950/30 hover:bg-purple-100/70 dark:hover:bg-purple-950/50 transition-colors cursor-pointer space-y-1"
                    >
                      <div className="flex items-center justify-between text-xs font-extrabold text-purple-700 dark:text-purple-300">
                        <span className="flex items-center gap-1.5"><FolderOpen className="w-4 h-4" /> Shared Materials</span>
                        <span>{resources.length} items</span>
                      </div>
                      <p className="text-[11px] text-slate-500 dark:text-slate-400">Study notes, QB sets &amp; shared mock tests</p>
                    </button>
                  </div>

                  {detail.is_manager && (
                    <div className="rounded-xl border border-slate-200 dark:border-slate-800 p-4 space-y-3">
                      <h4 className="text-xs font-extrabold uppercase text-slate-500 flex items-center gap-1.5">
                        <Settings className="w-3.5 h-3.5" /> Communication &amp; Classroom Controls
                      </h4>
                      <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                        {[
                          { mode: "all_members", label: "Teacher + Students Chat" },
                          { mode: "announcements_only", label: "Teacher Announcements Only" },
                          { mode: "read_only", label: "Read-Only Lock" },
                        ].map((m) => (
                          <button
                            key={m.mode}
                            type="button"
                            onClick={() => handleUpdateSetting({ chat_mode: m.mode })}
                            className={`px-3 py-2 rounded-lg border text-xs font-bold cursor-pointer ${
                              detail.chat_mode === m.mode ? "bg-blue-600 text-white border-blue-600" : "border-slate-200 dark:border-slate-700"
                            }`}
                          >
                            {m.label}
                          </button>
                        ))}
                      </div>
                      <div className="flex flex-wrap items-center justify-between gap-2 pt-2">
                        <label className="flex items-center gap-2 text-xs font-medium cursor-pointer">
                          <input
                            type="checkbox"
                            checked={detail.allow_student_attachments}
                            onChange={(e) => handleUpdateSetting({ allow_student_attachments: e.target.checked })}
                          />
                          Allow students to attach files in group chat
                        </label>
                        <button
                          type="button"
                          onClick={() => handleUpdateSetting({ is_archived: !detail.is_archived })}
                          className="px-3 py-1.5 rounded-lg border border-amber-300 text-amber-700 text-xs font-bold flex items-center gap-1 cursor-pointer"
                        >
                          <Archive className="w-3.5 h-3.5" />
                          {detail.is_archived ? "Unarchive Classroom" : "Archive Classroom"}
                        </button>
                      </div>
                    </div>
                  )}
                </div>
              )}
            </>
          )}
        </div>
      </div>

      {/* CREATE CLASSROOM MODAL */}
      {showCreateModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
          <div className="w-full max-w-lg rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 shadow-2xl space-y-4 max-h-[90vh] overflow-y-auto">
            <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
              <h3 className="text-sm font-black text-slate-900 dark:text-white">Create New Classroom Group</h3>
              <button type="button" onClick={() => setShowCreateModal(false)} className="cursor-pointer"><X className="w-4 h-4" /></button>
            </div>
            <form onSubmit={handleCreateClassroom} className="space-y-3 text-xs">
              <input value={newName} onChange={(e) => setNewName(e.target.value)} placeholder="Classroom Name (e.g., Computer Engineering — Final Year)" required className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950" />
              <div className="grid grid-cols-2 gap-2">
                <input value={newSubject} onChange={(e) => setNewSubject(e.target.value)} placeholder="Subject / Focus" className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950" />
                <input value={newBatch} onChange={(e) => setNewBatch(e.target.value)} placeholder="Semester / Batch (e.g. Sem 8)" className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950" />
              </div>
              <input value={newDept} onChange={(e) => setNewDept(e.target.value)} placeholder="Department / Institution Division" className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950" />
              <textarea value={newDesc} onChange={(e) => setNewDesc(e.target.value)} rows={2} placeholder="Description..." className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950" />

              <div className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 space-y-2 border border-slate-200 dark:border-slate-700">
                <label className="font-bold block">Select Existing Student Directory (Optional)</label>
                <select value={newDirId} onChange={(e) => { setNewDirId(e.target.value); setNewSelectedStudentIds([]); }} className="w-full px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950">
                  <option value="">-- Empty Classroom (Add manually later) --</option>
                  {directories.map((d) => (
                    <option key={d.id} value={d.id}>{d.name} ({d.student_count} students)</option>
                  ))}
                </select>
                {selectedDirObj && selectedDirObj.students.length > 0 && (
                  <div className="max-h-36 overflow-y-auto space-y-1 pt-1">
                    <div className="text-[11px] text-slate-500">Leave unchecked to import ALL {selectedDirObj.students.length} students, or select specific students:</div>
                    {selectedDirObj.students.map((st) => (
                      <label key={st.id} className="flex items-center gap-2 text-[11px] cursor-pointer">
                        <input
                          type="checkbox"
                          checked={newSelectedStudentIds.includes(st.id)}
                          onChange={(e) => {
                            setNewSelectedStudentIds((prev) =>
                              e.target.checked ? [...prev, st.id] : prev.filter((id) => id !== st.id)
                            );
                          }}
                        />
                        <span>{st.name} ({st.email || st.roll_number || "student"})</span>
                      </label>
                    ))}
                  </div>
                )}
              </div>

              <div className="flex justify-end gap-2 pt-2">
                <button type="button" onClick={() => setShowCreateModal(false)} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 font-bold cursor-pointer">Cancel</button>
                <button type="submit" disabled={creatingCls} className="px-4 py-2 rounded-xl bg-blue-600 text-white font-bold cursor-pointer">
                  {creatingCls ? "Creating..." : "Create Classroom"}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* SHARE RESOURCE PICKER MODAL */}
      {showSharePicker && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
          <div className="w-full max-w-lg rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 shadow-2xl space-y-3 max-h-[85vh] flex flex-col">
            <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-2">
              <h3 className="text-sm font-black">Share {pickerType.replace("_", " ")} to {detail?.name}</h3>
              <button type="button" onClick={() => setShowSharePicker(false)} className="cursor-pointer"><X className="w-4 h-4" /></button>
            </div>
            <input value={pickerNote} onChange={(e) => setPickerNote(e.target.value)} placeholder="Optional teacher note to post in chat..." className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-xs" />
            <div className="flex-1 overflow-y-auto space-y-2 pr-1">
              {pickerLoading ? (
                <div className="py-10 flex justify-center"><Loader2 className="w-5 h-5 animate-spin text-blue-600" /></div>
              ) : pickerItems.map((it) => (
                <div key={it.id} className="p-3 rounded-xl border border-slate-200 dark:border-slate-800 flex items-center justify-between gap-2 text-xs">
                  <div className="min-w-0">
                    <div className="font-bold text-slate-900 dark:text-white truncate">{it.title || it.name}</div>
                    <div className="text-[11px] text-slate-400 truncate">{it.category_display || it.company_name || it.category || ""}</div>
                  </div>
                  <button
                    type="button"
                    onClick={() => handleSharePickedItem(it)}
                    className="px-3 py-1.5 rounded-lg bg-blue-600 text-white font-bold shrink-0 cursor-pointer"
                  >
                    Share
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* ANNOUNCEMENT MODAL */}
      {showAnnModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
          <form onSubmit={handleCreateAnnouncement} className="w-full max-w-md rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 space-y-3 text-xs shadow-2xl">
            <div className="flex justify-between items-center border-b border-slate-100 dark:border-slate-800 pb-2">
              <h3 className="text-sm font-black">Post Classroom Announcement</h3>
              <button type="button" onClick={() => setShowAnnModal(false)}><X className="w-4 h-4" /></button>
            </div>
            <input value={annTitle} onChange={(e) => setAnnTitle(e.target.value)} placeholder="Title" required className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700" />
            <textarea value={annBody} onChange={(e) => setAnnBody(e.target.value)} rows={4} placeholder="Announcement details..." required className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700" />
            <div className="flex items-center justify-between">
              <select value={annPriority} onChange={(e) => setAnnPriority(e.target.value)} className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700">
                <option value="normal">Normal</option>
                <option value="important">Important</option>
                <option value="urgent">Urgent</option>
              </select>
              <label className="flex items-center gap-1.5">
                <input type="checkbox" checked={annPin} onChange={(e) => setAnnPin(e.target.checked)} /> Pin notice
              </label>
            </div>
            <button type="submit" className="w-full py-2 rounded-xl bg-blue-600 text-white font-bold cursor-pointer">Publish Announcement</button>
          </form>
        </div>
      )}

      {/* ASSIGNMENT MODAL */}
      {showAsgModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
          <form onSubmit={handleCreateAssignment} className="w-full max-w-md rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 space-y-3 text-xs shadow-2xl">
            <div className="flex justify-between items-center border-b border-slate-100 dark:border-slate-800 pb-2">
              <h3 className="text-sm font-black">Assign Learning Task</h3>
              <button type="button" onClick={() => setShowAsgModal(false)}><X className="w-4 h-4" /></button>
            </div>
            <input value={asgTitle} onChange={(e) => setAsgTitle(e.target.value)} placeholder="Task Title (e.g., Complete Python Fundamentals & Set 14)" required className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700" />
            <textarea value={asgDesc} onChange={(e) => setAsgDesc(e.target.value)} rows={3} placeholder="Instructions..." className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700" />
            <div className="grid grid-cols-2 gap-2">
              <select value={asgType} onChange={(e) => setAsgType(e.target.value)} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700">
                <option value="study_note">Study Note</option>
                <option value="question_bank_set">Question Bank Set</option>
                <option value="mock_test">Mock Test</option>
                <option value="exam">Published Exam</option>
                <option value="custom">Custom Task</option>
              </select>
              <input type="date" value={asgDue} onChange={(e) => setAsgDue(e.target.value)} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700" />
            </div>
            <button type="submit" className="w-full py-2 rounded-xl bg-emerald-600 text-white font-bold cursor-pointer">Assign to Class</button>
          </form>
        </div>
      )}

      {/* REVIEW SUBMISSIONS MODAL */}
      {reviewAsgId && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
          <div className="w-full max-w-lg rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 space-y-3 text-xs shadow-2xl max-h-[85vh] overflow-y-auto">
            <div className="flex justify-between items-center border-b border-slate-100 dark:border-slate-800 pb-2">
              <h3 className="text-sm font-black">Student Submissions</h3>
              <button type="button" onClick={() => setReviewAsgId(null)}><X className="w-4 h-4" /></button>
            </div>
            {reviewSubs.length === 0 ? (
              <p className="py-8 text-center text-slate-400">No submissions recorded yet.</p>
            ) : reviewSubs.map((s) => (
              <div key={s.id} className="p-3 rounded-xl border border-slate-200 dark:border-slate-800 space-y-1">
                <div className="flex justify-between font-bold">
                  <span>{s.student_name} ({s.student_email})</span>
                  <span className="text-emerald-600">{s.status}{s.score !== null && s.score !== undefined ? ` · ${s.score} pts` : ""}</span>
                </div>
                {s.response_text && <p className="text-slate-600 dark:text-slate-300">{s.response_text}</p>}
                {s.teacher_feedback && <p className="text-blue-600">Feedback: {s.teacher_feedback}</p>}
                <button
                  type="button"
                  onClick={() => handleScoreSubmission(reviewAsgId, s.id)}
                  className="mt-1 px-2.5 py-1 rounded-lg bg-blue-600 text-white font-bold cursor-pointer"
                >
                  Score &amp; Give Feedback
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
