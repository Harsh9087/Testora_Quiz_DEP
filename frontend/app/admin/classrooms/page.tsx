"use client";

import React, { useEffect, useState } from "react";
import { AlertTriangle, CheckCircle2, Loader2, MessageSquare, Shield, Trash2, Users } from "lucide-react";
import { apiFetch } from "@/lib/api";
import { useAuthStore } from "@/store/authStore";

export default function AdminClassroomsModerationPage() {
  const { token } = useAuthStore();
  const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const loadOverview = async () => {
    if (!activeToken) return;
    setLoading(true);
    try {
      const res = await apiFetch("/classrooms/admin/overview", { token: activeToken });
      if (res.ok) setData(await res.json());
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadOverview();
  }, [activeToken]);

  const handleResolve = async (reportId: string, hideMsg: boolean) => {
    if (!activeToken) return;
    await apiFetch(`/classrooms/admin/reports/${reportId}/resolve?hide_message=${hideMsg ? "true" : "false"}`, {
      method: "POST",
      token: activeToken,
    });
    loadOverview();
  };

  return (
    <div className="p-6 max-w-6xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-xl font-black text-slate-900 dark:text-white flex items-center gap-2">
            <Shield className="w-5 h-5 text-blue-600" />
            Classroom Groups &amp; Content Moderation
          </h1>
          <p className="text-xs text-slate-500 mt-0.5">Monitor active classrooms, storage footprint &amp; resolve reported messages.</p>
        </div>
        <button type="button" onClick={loadOverview} className="px-3 py-1.5 rounded-lg bg-slate-100 dark:bg-slate-800 text-xs font-bold cursor-pointer">
          Refresh
        </button>
      </div>

      {loading ? (
        <div className="py-16 flex justify-center"><Loader2 className="w-6 h-6 animate-spin text-blue-600" /></div>
      ) : data && (
        <>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {[
              { label: "Total Classrooms", val: data.total_classrooms, icon: Users },
              { label: "Active Groups", val: data.active_classrooms, icon: CheckCircle2 },
              { label: "Total Messages", val: data.total_messages, icon: MessageSquare },
              { label: "Open Reports", val: data.open_reports_count, icon: AlertTriangle },
            ].map((s) => {
              const Icon = s.icon;
              return (
                <div key={s.label} className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800">
                  <div className="flex items-center gap-2 text-xs text-slate-500 font-semibold">
                    <Icon className="w-4 h-4 text-blue-600" />
                    {s.label}
                  </div>
                  <div className="text-2xl font-black mt-1 text-slate-900 dark:text-white">{s.val}</div>
                </div>
              );
            })}
          </div>

          <div className="rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-5 space-y-3">
            <div className="flex items-center justify-between">
              <h2 className="text-sm font-bold">Open Moderation Reports</h2>
              <span className="text-xs text-slate-400">Chat Attachment Storage: {data.storage_mb} MB</span>
            </div>
            {(data.open_reports || []).length === 0 ? (
              <p className="py-8 text-center text-xs text-slate-400">No open abuse or spam reports.</p>
            ) : (
              <div className="space-y-2">
                {data.open_reports.map((r: any) => (
                  <div key={r.id} className="p-3 rounded-xl border border-slate-200 dark:border-slate-800 flex items-center justify-between gap-3 text-xs">
                    <div>
                      <div className="font-bold text-slate-900 dark:text-white">{r.reason}</div>
                      <div className="text-slate-400">Classroom: {r.classroom_id} · Message: {r.message_id}</div>
                    </div>
                    <div className="flex gap-2">
                      <button
                        type="button"
                        onClick={() => handleResolve(r.id, true)}
                        className="px-3 py-1.5 rounded-lg bg-rose-600 text-white font-bold flex items-center gap-1 cursor-pointer"
                      >
                        <Trash2 className="w-3.5 h-3.5" /> Hide Message
                      </button>
                      <button
                        type="button"
                        onClick={() => handleResolve(r.id, false)}
                        className="px-3 py-1.5 rounded-lg border border-slate-300 dark:border-slate-700 font-bold cursor-pointer"
                      >
                        Dismiss
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </>
      )}
    </div>
  );
}
