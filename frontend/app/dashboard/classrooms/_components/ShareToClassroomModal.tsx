"use client";

import React, { useEffect, useState } from "react";
import { CheckCircle2, Loader2, Share2, Users, X } from "lucide-react";
import { apiFetch } from "@/lib/api";
import { useAuthStore } from "@/store/authStore";

interface ClassroomOption {
  id: string;
  name: string;
  code: string;
  member_count: number;
  is_manager: boolean;
}

export function ShareToClassroomModal({
  open,
  onClose,
  resourceType,
  resourceId,
  resourceTitle,
}: {
  open: boolean;
  onClose: () => void;
  resourceType: "study_material" | "question_bank_set" | "mock_test" | "exam";
  resourceId: string;
  resourceTitle: string;
}) {
  const { token } = useAuthStore();
  const [classrooms, setClassrooms] = useState<ClassroomOption[]>([]);
  const [selectedClassroomId, setSelectedClassroomId] = useState("");
  const [note, setNote] = useState("");
  const [pinCard, setPinCard] = useState(false);
  const [loading, setLoading] = useState(false);
  const [sharing, setSharing] = useState(false);
  const [doneMessage, setDoneMessage] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;
    setDoneMessage(null);
    setErrorMsg(null);
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) return;
    setLoading(true);
    apiFetch("/classrooms/", { token: activeToken })
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        const list = (d?.classrooms || []).filter((c: ClassroomOption) => c.is_manager);
        setClassrooms(list);
        if (list.length > 0 && !selectedClassroomId) {
          setSelectedClassroomId(list[0].id);
        }
      })
      .catch(() => setErrorMsg("Could not load classrooms."))
      .finally(() => setLoading(false));
  }, [open, token]);

  if (!open) return null;

  const handleShare = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!selectedClassroomId) return;
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) return;
    setSharing(true);
    setErrorMsg(null);
    try {
      const res = await apiFetch(`/classrooms/${selectedClassroomId}/resources/share`, {
        method: "POST",
        token: activeToken,
        body: JSON.stringify({
          resource_type: resourceType,
          resource_id: resourceId,
          note: note.trim() || `Shared ${resourceTitle} with classroom`,
          post_to_chat: true,
          is_pinned: pinCard,
        }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) {
        setErrorMsg(data.detail || "Unable to share resource.");
      } else {
        setDoneMessage("Shared directly into classroom chat and Shared Resources!");
        setTimeout(() => {
          onClose();
        }, 900);
      }
    } catch {
      setErrorMsg("Network error sharing resource.");
    } finally {
      setSharing(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/70 backdrop-blur-xs">
      <div className="w-full max-w-md rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 shadow-2xl space-y-4">
        <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
          <div className="flex items-center gap-2 font-bold text-slate-900 dark:text-white text-sm">
            <Share2 className="w-4 h-4 text-blue-600" />
            <span>Share to Classroom Group</span>
          </div>
          <button type="button" onClick={onClose} className="text-slate-400 hover:text-slate-600 dark:hover:text-white cursor-pointer">
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/70 border border-slate-200 dark:border-slate-700 text-xs">
          <span className="text-[10px] uppercase font-bold text-slate-400 block">Selected Item</span>
          <span className="font-bold text-slate-800 dark:text-slate-100 line-clamp-2">{resourceTitle}</span>
        </div>

        {loading ? (
          <div className="py-6 flex justify-center text-slate-400">
            <Loader2 className="w-5 h-5 animate-spin" />
          </div>
        ) : classrooms.length === 0 ? (
          <div className="p-4 rounded-xl bg-amber-50 dark:bg-amber-950/40 text-amber-800 dark:text-amber-200 text-xs space-y-2">
            <p className="font-semibold">You have no active classrooms yet.</p>
            <a href="/dashboard/classrooms" className="inline-block font-bold underline">
              Create your first Classroom Group →
            </a>
          </div>
        ) : (
          <form onSubmit={handleShare} className="space-y-3">
            <div>
              <label className="block text-xs font-bold text-slate-600 dark:text-slate-300 mb-1">Select Classroom</label>
              <select
                value={selectedClassroomId}
                onChange={(e) => setSelectedClassroomId(e.target.value)}
                className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950 text-xs font-medium"
                required
              >
                {classrooms.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.name} ({c.member_count} members · {c.code})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-600 dark:text-slate-300 mb-1">Teacher Message (optional)</label>
              <textarea
                value={note}
                onChange={(e) => setNote(e.target.value)}
                rows={2}
                placeholder="e.g., Revise before Monday's placement assessment!"
                className="w-full px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-950 text-xs"
              />
            </div>

            <label className="flex items-center gap-2 text-xs text-slate-600 dark:text-slate-300 cursor-pointer">
              <input type="checkbox" checked={pinCard} onChange={(e) => setPinCard(e.target.checked)} className="rounded" />
              <span>Pin this resource card inside Classroom Chat & Resources</span>
            </label>

            {errorMsg && <p className="text-xs font-semibold text-rose-600">{errorMsg}</p>}
            {doneMessage && (
              <p className="text-xs font-semibold text-emerald-600 flex items-center gap-1">
                <CheckCircle2 className="w-4 h-4" />
                {doneMessage}
              </p>
            )}

            <div className="flex justify-end gap-2 pt-2">
              <button type="button" onClick={onClose} className="px-3 py-2 rounded-xl border border-slate-200 dark:border-slate-700 text-xs font-bold cursor-pointer">
                Cancel
              </button>
              <button
                type="submit"
                disabled={sharing}
                className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 disabled:opacity-60 cursor-pointer"
              >
                {sharing ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Users className="w-3.5 h-3.5" />}
                <span>Share Now</span>
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}
