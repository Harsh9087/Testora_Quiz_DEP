"use client";

import React, { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import {
  User,
  Mail,
  Camera,
  Edit2,
  Check,
  Upload,
  Trash2,
  RefreshCw,
  Coins,
  History,
  ShieldCheck,
  ChevronDown,
  ChevronUp,
  GraduationCap,
  ArrowLeft,
  Zap,
  Receipt,
  Download
} from "lucide-react";
import { apiFetch, getApiBase } from "@/lib/api";
import { downloadInvoicePdf } from "@/lib/invoiceDownload";
import { useAuthStore } from "@/store/authStore";
import { useToast } from "@/components/Toast";

interface StudentProfileData {
  id: string;
  email: string;
  full_name: string;
  role: string;
  avatar_url?: string | null;
  credits_balance?: number;
  bonus_credits?: number;
  bonus_days_remaining?: number;
  institution_name?: string | null;
  department_name?: string | null;
  roll_number?: string | null;
  division?: string | null;
  batch?: string | null;
}

interface RechargePackagePreview {
  id: string;
  name: string;
  credits: number;
  amount_paise: number;
  formatted_amount: string;
  popular?: boolean;
  badge?: string | null;
  description: string;
}

interface PaymentHistoryRecord {
  id: string;
  order_type: string;
  exam_id?: string;
  exam_name?: string;
  amount: number;
  currency: string;
  status: string;
  created_at: string;
}

interface CreditLedgerRecord {
  id: string;
  transaction_type: string;
  amount_credits: number;
  balance_after: number;
  description: string;
  created_at: string;
}

export default function StudentProfilePage() {
  const router = useRouter();
  const { token, fullName, role, logout, updateFullName } = useAuthStore();
  const { showToast } = useToast();

  const [loading, setLoading] = useState<boolean>(true);
  const [profile, setProfile] = useState<StudentProfileData | null>(null);
  const [creditTx, setCreditTx] = useState<CreditLedgerRecord[]>([]);
  const [payments, setPayments] = useState<PaymentHistoryRecord[]>([]);
  const [walletBalance, setWalletBalance] = useState<number>(0);
  const [bonusCredits, setBonusCredits] = useState<number>(0);
  const [bonusDaysRemaining, setBonusDaysRemaining] = useState<number>(0);
  const [packages, setPackages] = useState<RechargePackagePreview[]>([]);
  const [submissionsCount, setSubmissionsCount] = useState<number>(0);
  const [avgScore, setAvgScore] = useState<number>(0);

  // Edit Mode state
  const [isEditing, setIsEditing] = useState<boolean>(false);
  const [editName, setEditName] = useState<string>("");
  const [editAvatar, setEditAvatar] = useState<string>("");
  const [saving, setSaving] = useState<boolean>(false);
  const [imgError, setImgError] = useState<boolean>(false);
  const [uploadingPhoto, setUploadingPhoto] = useState<boolean>(false);

  // Section Expand/Hide State (Block Format)
  const [expandWallet, setExpandWallet] = useState<boolean>(true);
  const [expandInvoices, setExpandInvoices] = useState<boolean>(false);
  const [expandActivity, setExpandActivity] = useState<boolean>(true);
  const [expandLedger, setExpandLedger] = useState<boolean>(false);

  const getAvatarUrl = (url?: string | null) => {
    if (!url || url.trim() === "" || url.toLowerCase() === "none") return null;
    if (url.startsWith("http://") || url.startsWith("https://") || url.startsWith("data:")) {
      return url;
    }
    const baseUrl = getApiBase();
    return `${baseUrl}${url.startsWith("/") ? "" : "/"}${url}`;
  };

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    if (!file.type.startsWith("image/")) {
      showToast("Please choose a valid image file (JPG, PNG, WEBP)", "error");
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      showToast("Image file size must be less than 5MB", "error");
      return;
    }

    setUploadingPhoto(true);
    try {
      const formData = new FormData();
      formData.append("file", file);

      const baseUrl = getApiBase();
      const res = await fetch(`${baseUrl}/api/v1/auth/avatar/upload`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
        },
        body: formData,
      });

      if (res.ok) {
        const data = await res.json();
        setProfile((prev) => (prev ? { ...prev, avatar_url: data.avatar_url } : null));
        setEditAvatar(data.avatar_url || "");
        setImgError(false);
        showToast("Profile photo uploaded successfully!", "success");
      } else {
        const err = await res.json().catch(() => ({}));
        showToast(err.detail || "Failed to upload image", "error");
      }
    } catch (err: any) {
      showToast(err.message || "Failed to upload photo", "error");
    } finally {
      setUploadingPhoto(false);
    }
  };

  const handleRemovePhoto = async () => {
    setSaving(true);
    try {
      const res = await apiFetch("/auth/profile", {
        token,
        method: "PUT",
        body: JSON.stringify({
          avatar_url: "",
        }),
      });
      if (res.ok) {
        setProfile((prev) => (prev ? { ...prev, avatar_url: null } : null));
        setEditAvatar("");
        setImgError(false);
        showToast("Profile photo removed. Person icon restored.", "success");
      }
    } catch (err: any) {
      showToast(err.message || "Failed to remove photo", "error");
    } finally {
      setSaving(false);
    }
  };

  const loadData = async () => {
    const activeToken = token || (typeof window !== "undefined" ? localStorage.getItem("token") : null);
    if (!activeToken) {
      setLoading(false);
      return;
    }
    setLoading(true);
    try {
      // 1. Fetch Profile
      const meRes = await apiFetch("/auth/me", { token: activeToken });
      if (meRes.ok) {
        const uData: StudentProfileData = await meRes.json();
        setProfile(uData);
        setEditName(uData.full_name || fullName || "");
        setEditAvatar(uData.avatar_url || "");
        setImgError(false);
      }

      // 2. Fetch Credit Wallet Balance, Packages & Ledger (Safe fetch)
      try {
        const balRes = await apiFetch("/payments/credits/balance", { token: activeToken });
        if (balRes.ok) {
          const bData = await balRes.json();
          setWalletBalance(bData.credits_balance ?? 0);
          setBonusCredits(bData.bonus_credits ?? 0);
          setBonusDaysRemaining(bData.bonus_days_remaining ?? 0);
          if (Array.isArray(bData.packages)) {
            setPackages(bData.packages);
          }
        }
      } catch {}

      try {
        const payRes = await apiFetch("/payments/history", { token: activeToken });
        if (payRes.ok) {
          const pData = await payRes.json();
          setPayments(Array.isArray(pData) ? pData : []);
        }
      } catch {}

      try {
        const credRes = await apiFetch("/payments/credits/transactions", { token: activeToken });
        if (credRes.ok) {
          const cData = await credRes.json();
          setCreditTx(Array.isArray(cData) ? cData : []);
        }
      } catch {}

      // 3. Fetch Submissions stats
      try {
        const subRes = await apiFetch("/reports/my-submissions", { token: activeToken });
        if (subRes.ok) {
          const sData = await subRes.json();
          if (Array.isArray(sData)) {
            setSubmissionsCount(sData.length);
            if (sData.length > 0) {
              const total = sData.reduce((acc, cur) => acc + (Number(cur.percentage) || 0), 0);
              setAvgScore(Math.round(total / sData.length));
            }
          }
        }
      } catch {}

    } catch (err: any) {
      showToast(err.message || "Failed to load account data", "error");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
    const handleCreditsUpdated = () => loadData();
    if (typeof window !== "undefined") {
      window.addEventListener("credits-updated", handleCreditsUpdated);
    }

    return () => {
      if (typeof window !== "undefined") {
        window.removeEventListener("credits-updated", handleCreditsUpdated);
      }
    };
  }, [token]);

  const handleSaveProfile = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!editName.trim()) {
      showToast("Name cannot be empty", "error");
      return;
    }

    setSaving(true);
    try {
      const res = await apiFetch("/auth/profile", {
        token,
        method: "PUT",
        body: JSON.stringify({
          full_name: editName.trim(),
          avatar_url: editAvatar.trim() || null,
        }),
      });

      if (res.ok) {
        const updated = await res.json();
        setProfile(updated);
        updateFullName(updated.full_name);
        setIsEditing(false);
        showToast("Profile updated successfully!", "success");
      } else {
        const err = await res.json().catch(() => ({}));
        showToast(err.detail || "Failed to update profile", "error");
      }
    } catch (err: any) {
      showToast(err.message || "Failed to save profile", "error");
    } finally {
      setSaving(false);
    }
  };

  const handleDownloadReceipt = async (orderId: string) => {
    try {
      await downloadInvoicePdf(orderId);
    } catch (err: any) {
      showToast(err?.message || "Failed to download PDF receipt", "error");
    }
  };

  const openRechargeModal = (packageId?: string) => {
    if (typeof window !== "undefined") {
      window.dispatchEvent(new CustomEvent("open-credit-recharge", { detail: { packageId } }));
    }
  };

  const displayBalance = walletBalance || profile?.credits_balance || 0;
  const quickPackages: RechargePackagePreview[] =
    packages.length > 0
      ? packages.slice(0, 3)
      : [
          {
            id: "pkg_1000",
            name: "Starter",
            credits: 1000,
            amount_paise: 10000,
            formatted_amount: "₹100",
            description: "1,000 Credits",
          },
          {
            id: "pkg_2200",
            name: "Growth",
            credits: 2200,
            amount_paise: 20000,
            formatted_amount: "₹200",
            popular: true,
            badge: "Popular",
            description: "2,200 (+10%)",
          },
          {
            id: "pkg_6000",
            name: "Pro",
            credits: 6000,
            amount_paise: 50000,
            formatted_amount: "₹500",
            description: "6,000 (+20%)",
          },
        ];

  return (
    <div className="max-w-4xl mx-auto space-y-4 sm:space-y-5 pb-16 px-2.5 sm:px-4">
      {/* ══════════════════════════════════════════════════════
          TOP NAVIGATION BAR
         ══════════════════════════════════════════════════════ */}
      <div className="flex items-center justify-between pt-2">
        <button
          type="button"
          onClick={() => {
            if (typeof window !== "undefined" && window.innerWidth < 768) {
              window.dispatchEvent(new CustomEvent("open-sidebar-menu"));
            } else {
              router.push("/dashboard/student");
            }
          }}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] text-xs font-bold text-slate-700 dark:text-slate-200 hover:text-blue-600 dark:hover:text-blue-400 transition-colors shadow-2xs group cursor-pointer"
          title="Open Menu / Return to Dashboard"
        >
          <ArrowLeft className="h-4 w-4 transition-transform group-hover:-translate-x-0.5 text-slate-500 dark:text-slate-400 group-hover:text-blue-600 dark:group-hover:text-blue-400" />
          <span>Back</span>
        </button>

        <button
          type="button"
          onClick={loadData}
          disabled={loading}
          className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] text-xs font-semibold text-[#64748B] dark:text-[#A3B1C6] hover:text-[#111827] dark:hover:text-[#F1F5F9] transition-colors shadow-2xs cursor-pointer"
        >
          <RefreshCw className={`h-3.5 w-3.5 ${loading ? "animate-spin text-blue-600" : ""}`} />
          <span>Refresh</span>
        </button>
      </div>

      {/* ══════════════════════════════════════════════════════
          BLOCK 1: PERSONAL PROFILE (Essential Info)
         ══════════════════════════════════════════════════════ */}
      <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl p-4 sm:p-5 shadow-xs">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3.5 sm:gap-4">
          <div className="flex items-start sm:items-center gap-3.5 sm:gap-4 min-w-0 flex-1">
            {/* Avatar with fallback Person icon */}
            <div className="relative shrink-0">
              {getAvatarUrl(profile?.avatar_url) && !imgError ? (
                <img
                  src={getAvatarUrl(profile?.avatar_url)!}
                  alt={profile?.full_name || "Profile"}
                  onError={() => setImgError(true)}
                  className="w-14 h-14 sm:w-16 sm:h-16 rounded-full object-cover border-2 border-[#E2E8F0] dark:border-[#263449] shadow-xs bg-[#F8FAFC] dark:bg-[#0B1120]"
                />
              ) : (
                <div 
                  className="w-14 h-14 sm:w-16 sm:h-16 rounded-full bg-[#EFF6FF] dark:bg-[#172B4D] border-2 border-[#E2E8F0] dark:border-[#263449] flex items-center justify-center text-[#1E3A8A] dark:text-[#60A5FA] shadow-xs"
                  title="Profile Avatar"
                >
                  <User className="w-7 h-7 sm:w-8 sm:h-8 text-[#1E3A8A] dark:text-[#60A5FA]" />
                </div>
              )}

              {/* Upload photo overlay button */}
              <label 
                className="absolute -bottom-0.5 -right-0.5 bg-[#2563EB] hover:bg-[#1D4ED8] text-white p-1 rounded-full shadow-md cursor-pointer transition-transform hover:scale-110 active:scale-95"
                title="Change Photo"
              >
                {uploadingPhoto ? (
                  <RefreshCw className="h-3 w-3 animate-spin" />
                ) : (
                  <Camera className="h-3 w-3" />
                )}
                <input
                  type="file"
                  accept="image/png,image/jpeg,image/webp"
                  onChange={handleFileUpload}
                  className="hidden"
                  disabled={uploadingPhoto}
                />
              </label>
            </div>

            {/* Profile Identity Details */}
            <div className="min-w-0 flex-1">
              <div className="flex items-center gap-2 flex-wrap">
                <h1 className="text-base sm:text-lg font-bold text-[#111827] dark:text-[#F1F5F9] leading-tight break-words">
                  {profile?.full_name || fullName || "Student Candidate"}
                </h1>
                <span className="px-2 py-0.5 rounded-md text-[10px] font-bold uppercase bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/20 shrink-0">
                  {profile?.role || role || "STUDENT"}
                </span>
              </div>
              <div className="text-xs text-[#64748B] dark:text-[#A3B1C6] mt-1 flex items-center gap-1.5 min-w-0">
                <Mail className="h-3.5 w-3.5 shrink-0" />
                <span className="truncate">{profile?.email}</span>
              </div>
              <div className="mt-2 flex flex-wrap items-center gap-1.5 text-[11px] text-[#64748B] dark:text-[#A3B1C6]">
                <span className="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800/80 text-slate-700 dark:text-slate-300 font-medium">
                  {profile?.institution_name || "Testora Quiz Academy"}
                </span>
                {profile?.roll_number && (
                  <span className="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800/80 text-slate-700 dark:text-slate-300 font-semibold font-mono">
                    {profile.roll_number}
                  </span>
                )}
                {profile?.division && (
                  <span className="inline-flex items-center px-2 py-0.5 rounded-md bg-slate-100 dark:bg-slate-800/80 text-slate-700 dark:text-slate-300">
                    Div: {profile.division}
                  </span>
                )}
              </div>
            </div>
          </div>

          <div className="flex items-center gap-2 w-full sm:w-auto shrink-0">
            {!isEditing ? (
              <button
                type="button"
                onClick={() => setIsEditing(true)}
                className="w-full sm:w-auto justify-center flex items-center gap-1.5 px-3.5 py-2 sm:py-1.5 rounded-xl bg-[#F8FAFC] dark:bg-[#17243A] hover:bg-[#F1F5F9] dark:hover:bg-[#1E3A8A]/30 text-xs font-semibold text-[#111827] dark:text-[#F1F5F9] transition-all cursor-pointer border border-[#E2E8F0] dark:border-[#263449]"
              >
                <Edit2 className="h-3.5 w-3.5" />
                <span>Edit Profile</span>
              </button>
            ) : (
              <button
                type="button"
                onClick={() => setIsEditing(false)}
                className="w-full sm:w-auto justify-center px-3.5 py-2 sm:py-1.5 rounded-xl bg-gray-200 dark:bg-gray-800 text-xs font-semibold text-[#64748B] dark:text-[#A3B1C6] cursor-pointer"
              >
                Close
              </button>
            )}
          </div>
        </div>

        {/* Inline Edit Form */}
        {isEditing && (
          <form onSubmit={handleSaveProfile} className="mt-4 pt-4 border-t border-[#E2E8F0] dark:border-[#263449] space-y-3">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label className="block text-[11px] font-bold text-[#64748B] dark:text-[#A3B1C6] uppercase mb-1">
                  Full Name
                </label>
                <input
                  type="text"
                  value={editName}
                  onChange={(e) => setEditName(e.target.value)}
                  className="w-full px-3 py-2 text-xs rounded-xl bg-[#F8FAFC] dark:bg-[#0B1120] border border-[#E2E8F0] dark:border-[#263449] text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-[#2563EB]"
                />
              </div>

              <div>
                <label className="block text-[11px] font-bold text-[#64748B] dark:text-[#A3B1C6] uppercase mb-1">
                  Image URL (Optional)
                </label>
                <input
                  type="text"
                  value={editAvatar}
                  onChange={(e) => {
                    setEditAvatar(e.target.value);
                    setImgError(false);
                  }}
                  placeholder="https://..."
                  className="w-full px-3 py-2 text-xs rounded-xl bg-[#F8FAFC] dark:bg-[#0B1120] border border-[#E2E8F0] dark:border-[#263449] text-[#111827] dark:text-[#F1F5F9] focus:outline-none focus:ring-1 focus:ring-[#2563EB]"
                />
              </div>
            </div>

            <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
              <div className="flex items-center gap-2">
                <label className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-[#2563EB] text-white text-xs font-bold hover:bg-[#1D4ED8] transition-all cursor-pointer">
                  <Upload className="h-3 w-3" />
                  <span>{uploadingPhoto ? "Uploading..." : "Upload Photo"}</span>
                  <input
                    type="file"
                    accept="image/png,image/jpeg,image/webp"
                    onChange={handleFileUpload}
                    className="hidden"
                    disabled={uploadingPhoto}
                  />
                </label>

                {(profile?.avatar_url || editAvatar) && (
                  <button
                    type="button"
                    onClick={handleRemovePhoto}
                    disabled={saving}
                    className="flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-red-200 dark:border-red-900/40 text-red-600 text-xs font-medium hover:bg-red-50 dark:hover:bg-red-950/20 cursor-pointer"
                  >
                    <Trash2 className="h-3 w-3" />
                    <span>Reset to Person Icon</span>
                  </button>
                )}
              </div>

              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={() => setIsEditing(false)}
                  className="px-3 py-1.5 text-xs text-[#64748B] dark:text-[#A3B1C6] hover:text-[#111827] cursor-pointer"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  disabled={saving}
                  className="flex items-center gap-1.5 px-4 py-1.5 bg-[#2563EB] text-white rounded-xl text-xs font-bold shadow-xs hover:bg-[#1D4ED8] disabled:opacity-50 cursor-pointer"
                >
                  {saving ? <RefreshCw className="h-3 w-3 animate-spin" /> : <Check className="h-3 w-3" />}
                  <span>Save Changes</span>
                </button>
              </div>
            </div>
          </form>
        )}
      </div>

      {/* ══════════════════════════════════════════════════════
          BLOCK 2: PREPAID CREDITS WALLET (Expand / Hide)
         ══════════════════════════════════════════════════════ */}
      <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-xs overflow-hidden">
        <div 
          onClick={() => setExpandWallet(!expandWallet)}
          className="p-3.5 sm:p-4 flex items-center justify-between gap-3 cursor-pointer hover:bg-[#F8FAFC]/60 dark:hover:bg-[#17243A]/60 transition-colors select-none"
        >
          <div className="flex items-center gap-2.5 sm:gap-3 min-w-0 flex-1">
            <div className="p-2 rounded-xl bg-amber-500/10 text-amber-600 dark:text-amber-400 shrink-0">
              <Coins className="h-4.5 w-4.5" />
            </div>
            <div className="min-w-0 flex-1">
              <h2 className="text-xs sm:text-sm font-bold text-[#111827] dark:text-[#F1F5F9] truncate">
                Credits &amp; Balance
              </h2>
              <p className="text-[10px] sm:text-[11px] text-[#64748B] dark:text-[#A3B1C6] truncate">
                For assessments &amp; mock tests
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 sm:gap-2.5 shrink-0 self-center">
            <span className="inline-flex items-center gap-1 text-xs font-black text-amber-600 dark:text-amber-400 px-2.5 py-1 rounded-xl bg-amber-500/10 border border-amber-500/20 whitespace-nowrap shrink-0 shadow-xs">
              <span>{displayBalance.toLocaleString()}</span>
              <span>Credits</span>
            </span>
            <div className="p-1 rounded-lg text-[#64748B] dark:text-[#A3B1C6] shrink-0">
              {expandWallet ? (
                <ChevronUp className="h-4 w-4" />
              ) : (
                <ChevronDown className="h-4 w-4" />
              )}
            </div>
          </div>
        </div>

        {expandWallet && (
          <div className="p-3.5 sm:p-5 pt-0 border-t border-[#E2E8F0]/60 dark:border-[#263449] space-y-4">
            <div className="p-3.5 sm:p-4 rounded-2xl bg-gradient-to-br from-amber-500/10 via-amber-500/5 to-transparent border border-amber-200/80 dark:border-amber-800/50 flex flex-col sm:flex-row sm:items-center justify-between gap-3 mt-3.5 sm:mt-4">
              <div className="space-y-1">
                <div className="text-xs font-bold text-[#64748B] dark:text-[#A3B1C6]">
                  Current Available Balance
                </div>
                <div className="text-2xl sm:text-3xl font-black text-amber-600 dark:text-amber-400">
                  {displayBalance.toLocaleString()} Credits
                </div>
                {bonusCredits > 0 && (
                  <div className="pt-0.5 flex items-center gap-1.5 text-[11px] font-semibold text-emerald-600 dark:text-emerald-400 flex-wrap">
                    <span className="px-1.5 py-0.5 rounded-md bg-emerald-100 dark:bg-emerald-950/70 border border-emerald-300 dark:border-emerald-700/60 text-[10px] font-bold">
                      {bonusCredits.toLocaleString()} Welcome Bonus
                    </span>
                    {bonusDaysRemaining > 0 && (
                      <span>• {bonusDaysRemaining} {bonusDaysRemaining === 1 ? "day" : "days"} left</span>
                    )}
                  </div>
                )}
                <p className="text-[11px] text-[#64748B] dark:text-[#A3B1C6]">
                  Prepaid credits unlock paid mock tests &amp; study materials instantly without re-entering card details.
                </p>
              </div>

              <div className="flex flex-wrap items-center gap-2 shrink-0">
                <button
                  type="button"
                  onClick={() => openRechargeModal()}
                  className="w-full sm:w-auto justify-center px-4 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 transition-all shadow-xs cursor-pointer active:scale-95"
                >
                  <Zap className="h-3.5 w-3.5 fill-current" />
                  <span>Recharge Credits</span>
                </button>
                <button
                  type="button"
                  onClick={() => setExpandLedger(!expandLedger)}
                  className="w-full sm:w-auto justify-center px-3.5 py-2 rounded-xl border border-[#E2E8F0] dark:border-[#263449] text-xs font-semibold text-[#64748B] dark:text-[#A3B1C6] hover:text-[#111827] dark:hover:text-white bg-white dark:bg-[#111C31] flex items-center gap-1.5 transition-all shadow-xs cursor-pointer"
                >
                  <History className="h-3.5 w-3.5 text-amber-500" />
                  <span>{expandLedger ? "Hide Ledger" : "View Credit Activity"}</span>
                </button>
              </div>
            </div>

            {/* Quick Top-Up Packages (Matches Teacher Wallet UI) */}
            <div>
              <div className="text-[11px] font-bold text-[#64748B] dark:text-[#A3B1C6] uppercase tracking-wider mb-2.5">
                Quick Top-Up Packages
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 sm:gap-3 pt-0 sm:pt-1">
                {quickPackages.map((pkg) => {
                  const isPop = Boolean(pkg.popular);
                  const badgeText = pkg.badge || "Popular";
                  return (
                    <button
                      key={pkg.id}
                      type="button"
                      onClick={() => openRechargeModal(pkg.id)}
                      className={`w-full rounded-xl cursor-pointer transition-all relative flex items-center justify-between gap-3 p-3.5 text-left sm:block sm:text-center sm:p-3.5 ${
                        isPop
                          ? "border-2 border-amber-500 bg-amber-50/40 dark:bg-amber-950/20 hover:border-amber-600 shadow-xs sm:pt-4"
                          : "border border-[#E2E8F0] dark:border-[#263449] bg-white dark:bg-[#111C31] hover:border-amber-400 dark:hover:border-amber-500 shadow-2xs"
                      }`}
                    >
                      {isPop && (
                        <span className="hidden sm:inline-block sm:absolute sm:-top-2.5 sm:left-1/2 sm:-translate-x-1/2 px-2 py-0.5 rounded-full text-[9px] font-black uppercase tracking-wide bg-amber-500 text-white shadow-2xs whitespace-nowrap">
                          {badgeText}
                        </span>
                      )}

                      <div className="min-w-0 flex-1">
                        <div className="flex items-center gap-1.5 sm:justify-center flex-wrap">
                          <span
                            className={`text-xs font-bold leading-snug ${
                              isPop ? "text-amber-900 dark:text-amber-200" : "text-slate-800 dark:text-slate-200"
                            }`}
                          >
                            {pkg.name}
                          </span>
                          {isPop && (
                            <span className="sm:hidden inline-flex items-center px-1.5 py-0.5 rounded text-[9px] font-black uppercase bg-amber-500 text-white whitespace-nowrap">
                              {badgeText}
                            </span>
                          )}
                        </div>
                        <div className="text-[11px] text-amber-600 dark:text-amber-400 font-semibold mt-0.5 sm:hidden">
                          {pkg.description || `${pkg.credits.toLocaleString()} Credits`}
                        </div>
                      </div>

                      <div className="shrink-0 text-right sm:text-center sm:mt-1">
                        <div className="text-base sm:text-lg font-black text-slate-900 dark:text-white leading-tight">
                          {pkg.formatted_amount}
                        </div>
                        <div className="hidden sm:block text-[11px] text-amber-600 dark:text-amber-400 font-bold mt-1 truncate">
                          {pkg.description || `${pkg.credits.toLocaleString()} Credits`}
                        </div>
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Credit Transaction Ledger */}
            {expandLedger && (
              <div className="mt-3 space-y-2">
                <div className="text-xs font-bold text-[#111827] dark:text-[#F1F5F9] flex items-center gap-1.5">
                  <ShieldCheck className="h-3.5 w-3.5 text-emerald-500" />
                  <span>Credit Ledger History</span>
                </div>

                {creditTx.length === 0 ? (
                  <div className="p-4 rounded-xl bg-[#F8FAFC] dark:bg-[#17243A] text-center text-xs text-[#64748B]">
                    No transactions recorded yet.
                  </div>
                ) : (
                  <div className="overflow-x-auto scrollbar-none rounded-xl border border-[#E2E8F0] dark:border-[#263449]">
                    <table className="w-full text-left text-xs">
                      <thead className="bg-[#F8FAFC] dark:bg-[#17243A] text-[#64748B] border-b border-[#E2E8F0] dark:border-[#263449]">
                        <tr>
                          <th className="py-2.5 px-3">Type</th>
                          <th className="py-2.5 px-3">Description</th>
                          <th className="py-2.5 px-3">Credits</th>
                          <th className="py-2.5 px-3">Balance After</th>
                          <th className="py-2.5 px-3">Date</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-[#E2E8F0]/60 dark:divide-[#263449]">
                        {creditTx.map((tx) => (
                          <tr key={tx.id} className="hover:bg-[#F8FAFC]/50 dark:hover:bg-[#17243A]/50">
                            <td className="py-2 px-3 font-semibold text-emerald-600 dark:text-emerald-400">
                              {tx.transaction_type}
                            </td>
                            <td className="py-2 px-3 text-[#64748B] dark:text-[#A3B1C6] max-w-xs truncate">
                              {tx.description}
                            </td>
                            <td className="py-2 px-3 font-bold text-[#111827] dark:text-[#F1F5F9]">
                              {tx.amount_credits >= 0 ? `+${tx.amount_credits.toLocaleString()}` : tx.amount_credits.toLocaleString()}
                            </td>
                            <td className="py-2 px-3 text-[#64748B]">
                              {tx.balance_after.toLocaleString()}
                            </td>
                            <td className="py-2 px-3 text-[#64748B] whitespace-nowrap">
                              {new Date(tx.created_at).toLocaleDateString()}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </div>
            )}
          </div>
        )}
      </div>

      {/* ══════════════════════════════════════════════════════
          BLOCK 2B: PAYMENT INVOICES & RECEIPTS (Collapsible)
         ══════════════════════════════════════════════════════ */}
      <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-xs overflow-hidden">
        <div
          onClick={() => setExpandInvoices(!expandInvoices)}
          className="flex items-center justify-between p-3.5 sm:p-4 cursor-pointer hover:bg-[#F8FAFC]/60 dark:hover:bg-[#17243A]/60 transition-colors select-none"
        >
          <div className="flex items-center gap-2.5 sm:gap-3 min-w-0 flex-1">
            <div className="p-2 rounded-xl bg-blue-500/10 text-blue-600 dark:text-blue-400 shrink-0">
              <Receipt className="h-4.5 w-4.5" />
            </div>
            <div className="min-w-0 flex-1">
              <h2 className="text-xs sm:text-sm font-bold text-[#111827] dark:text-[#F1F5F9] truncate">
                Payment Invoices
              </h2>
              <p className="text-[10px] sm:text-[11px] text-[#64748B] dark:text-[#A3B1C6] truncate">
                Official GST tax receipts
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 sm:gap-2.5 shrink-0">
            <span className="px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300 whitespace-nowrap">
              {payments.length} {payments.length === 1 ? "invoice" : "invoices"}
            </span>
            {expandInvoices ? (
              <ChevronUp className="h-4 w-4 text-[#64748B]" />
            ) : (
              <ChevronDown className="h-4 w-4 text-[#64748B]" />
            )}
          </div>
        </div>

        {expandInvoices && (
          <div className="p-3.5 sm:p-5 pt-0 border-t border-[#E2E8F0]/60 dark:border-[#263449]">
            {payments.length === 0 ? (
              <div className="py-6 text-center text-xs text-[#64748B] dark:text-[#A3B1C6]">
                No payment invoices found yet.
              </div>
            ) : (
              <>
                <div className="sm:hidden space-y-2.5 pt-3">
                  {payments.map((p) => {
                    const isPaid = p.status === "paid";
                    return (
                      <div
                        key={p.id}
                        className="p-3 rounded-xl border border-[#E2E8F0] dark:border-[#263449] bg-[#F8FAFC] dark:bg-[#17243A] space-y-2"
                      >
                        <div className="flex items-center justify-between gap-2">
                          <span className="text-[11px] text-[#64748B]">
                            {new Date(p.created_at).toLocaleDateString("en-IN", {
                              day: "2-digit",
                              month: "short",
                              year: "numeric",
                            })}
                          </span>
                          <span
                            className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase ${
                              isPaid ? "bg-emerald-500/10 text-emerald-600 dark:text-emerald-400" : "bg-red-500/10 text-red-600"
                            }`}
                          >
                            {p.status}
                          </span>
                        </div>
                        <div className="flex items-center justify-between gap-2">
                          <span className="text-xs font-bold text-[#111827] dark:text-[#F1F5F9] truncate">
                            {p.exam_name || (p.order_type === "CREDIT_RECHARGE" ? "Credit Recharge" : "Wallet Purchase")}
                          </span>
                          <span className="text-xs font-black text-[#111827] dark:text-white shrink-0">
                            ₹{(p.amount / 100).toFixed(2)}
                          </span>
                        </div>
                        {isPaid && (
                          <button
                            type="button"
                            onClick={() => handleDownloadReceipt(p.id)}
                            className="w-full mt-1 py-1.5 rounded-lg border border-[#E2E8F0] dark:border-[#263449] bg-white dark:bg-[#111C31] text-[11px] font-bold text-blue-600 dark:text-blue-400 flex items-center justify-center gap-1.5 cursor-pointer"
                          >
                            <Download className="h-3 w-3" />
                            <span>Download Tax Receipt PDF</span>
                          </button>
                        )}
                      </div>
                    );
                  })}
                </div>

                <div className="hidden sm:block overflow-x-auto pt-3">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="border-b border-[#E2E8F0] dark:border-[#263449] text-[10px] font-bold text-[#64748B] uppercase">
                        <th className="py-2.5 px-3">Date</th>
                        <th className="py-2.5 px-3">Description</th>
                        <th className="py-2.5 px-3">Amount</th>
                        <th className="py-2.5 px-3">Status</th>
                        <th className="py-2.5 px-3 text-right">Receipt</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#E2E8F0]/60 dark:divide-[#263449]">
                      {payments.map((p) => {
                        const isPaid = p.status === "paid";
                        return (
                          <tr key={p.id} className="hover:bg-[#F8FAFC]/50 dark:hover:bg-[#17243A]/50">
                            <td className="py-2.5 px-3 text-[#64748B] whitespace-nowrap">
                              {new Date(p.created_at).toLocaleDateString("en-IN", {
                                day: "2-digit",
                                month: "short",
                                year: "numeric",
                              })}
                            </td>
                            <td className="py-2.5 px-3 font-semibold text-[#111827] dark:text-[#F1F5F9]">
                              {p.exam_name || (p.order_type === "CREDIT_RECHARGE" ? "Credit Recharge" : "Wallet Purchase")}
                            </td>
                            <td className="py-2.5 px-3 font-bold text-[#111827] dark:text-white whitespace-nowrap">
                              ₹{(p.amount / 100).toFixed(2)}
                            </td>
                            <td className="py-2.5 px-3 whitespace-nowrap">
                              <span
                                className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase ${
                                  isPaid ? "bg-emerald-500/10 text-emerald-600 dark:text-emerald-400" : "bg-red-500/10 text-red-600"
                                }`}
                              >
                                {p.status}
                              </span>
                            </td>
                            <td className="py-2.5 px-3 text-right whitespace-nowrap">
                              {isPaid && (
                                <button
                                  type="button"
                                  onClick={() => handleDownloadReceipt(p.id)}
                                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-blue-200 dark:border-blue-900/60 bg-blue-50 dark:bg-blue-950/40 text-[11px] font-bold text-blue-600 dark:text-blue-400 hover:bg-blue-600 hover:text-white transition-all cursor-pointer"
                                >
                                  <Download className="h-3 w-3" />
                                  <span>PDF</span>
                                </button>
                              )}
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              </>
            )}
          </div>
        )}
      </div>

      {/* ══════════════════════════════════════════════════════
          BLOCK 3: ACADEMIC ACTIVITY & EXAM SUMMARY (Expand / Hide)
         ══════════════════════════════════════════════════════ */}
      <div className="bg-white dark:bg-[#111C31] border border-[#E2E8F0] dark:border-[#263449] rounded-2xl shadow-xs overflow-hidden">
        <div 
          onClick={() => setExpandActivity(!expandActivity)}
          className="p-3.5 sm:p-4 flex items-center justify-between gap-3 cursor-pointer hover:bg-[#F8FAFC]/60 dark:hover:bg-[#17243A]/60 transition-colors"
        >
          <div className="flex items-center gap-2.5 sm:gap-3 min-w-0 flex-1">
            <div className="p-2 rounded-xl bg-blue-500/10 text-blue-600 dark:text-blue-400 shrink-0">
              <GraduationCap className="h-4.5 w-4.5" />
            </div>
            <div className="min-w-0 flex-1">
              <h2 className="text-xs sm:text-sm font-bold text-[#111827] dark:text-[#F1F5F9] truncate">
                Academic Summary
              </h2>
              <p className="text-[10px] sm:text-[11px] text-[#64748B] dark:text-[#A3B1C6] truncate">
                Exam scores &amp; attempt history
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 shrink-0">
            <span className="text-[11px] font-bold text-[#64748B] px-2 py-0.5 rounded bg-[#F8FAFC] dark:bg-[#17243A] whitespace-nowrap">
              {submissionsCount} Attempts
            </span>
            {expandActivity ? (
              <ChevronUp className="h-4 w-4 text-[#64748B] shrink-0" />
            ) : (
              <ChevronDown className="h-4 w-4 text-[#64748B] shrink-0" />
            )}
          </div>
        </div>

        {expandActivity && (
          <div className="p-3.5 sm:p-5 pt-0 border-t border-[#E2E8F0]/60 dark:border-[#263449] space-y-4">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-3.5 sm:mt-4">
              <div className="p-3.5 sm:p-4 rounded-xl bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449]">
                <div className="text-[11px] font-bold text-[#64748B] uppercase tracking-wider">
                  Total Completed Submissions
                </div>
                <div className="text-2xl font-black text-[#111827] dark:text-[#F1F5F9] mt-0.5">
                  {submissionsCount}
                </div>
                <p className="text-xs text-[#64748B] mt-1">
                  Exams attended & graded
                </p>
              </div>

              <div className="p-3.5 sm:p-4 rounded-xl bg-[#F8FAFC] dark:bg-[#17243A] border border-[#E2E8F0] dark:border-[#263449]">
                <div className="text-[11px] font-bold text-[#64748B] uppercase tracking-wider">
                  Average Assessment Score
                </div>
                <div className="text-2xl font-black text-emerald-600 dark:text-emerald-400 mt-0.5">
                  {avgScore}%
                </div>
                <p className="text-xs text-[#64748B] mt-1">
                  Cumulative percentage average
                </p>
              </div>
            </div>

            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-3 border-t border-[#E2E8F0]/60 dark:border-[#263449]/60">
              <span className="text-xs text-[#64748B] dark:text-[#A3B1C6]">
                Ready to take a new test?
              </span>
              <Link
                href="/dashboard/student"
                className="w-full sm:w-auto text-center px-4 py-2 rounded-xl bg-[#2563EB] text-white text-xs font-bold hover:bg-[#1D4ED8] transition-colors shadow-xs"
              >
                Go to Active Assessments
              </Link>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
