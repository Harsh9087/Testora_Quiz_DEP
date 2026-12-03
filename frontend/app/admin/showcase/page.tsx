"use client";

import React, { useCallback, useEffect, useState } from "react";
import {
  Building2,
  Quote,
  Compass,
  Layers,
  Plus,
  Trash2,
  Upload,
  Save,
  ArrowUp,
  ArrowDown,
  Eye,
  EyeOff,
  CheckCircle2,
  AlertCircle,
  RefreshCw,
  ShieldCheck,
  Sparkles,
  MapPin,
} from "lucide-react";
import { apiFetch, getApiBase } from "@/lib/api";
import type {
  ShowcaseSectionConfig,
  ShowcaseInstitutionItem,
  ShowcaseTestimonialItem,
  MaharashtraNetworkCity,
  MaharashtraNetworkConfig,
} from "@/components/SocialProofShowcase";

interface ShowcaseConfigState {
  sections: ShowcaseSectionConfig[];
  institutions: ShowcaseInstitutionItem[];
  testimonials: ShowcaseTestimonialItem[];
  maharashtra_network: MaharashtraNetworkConfig;
}

interface FeedbackCandidate {
  id: string;
  feedback_code: string;
  name: string;
  email: string;
  role: string | null;
  user_type: string | null;
  rating: number | null;
  message: string;
  status: string;
  is_public_testimonial: boolean;
  created_at: string | null;
}

const MAHARASHTRA_CITIES = [
  "Nagpur",
  "Bhandara",
  "Gondia",
  "Wardha",
  "Chandrapur",
  "Amravati",
  "Yavatmal",
  "Akola",
  "Gadchiroli",
];

function resolveLogoPreview(url?: string | null): string | null {
  if (!url) return null;
  if (url.startsWith("http://") || url.startsWith("https://") || url.startsWith("data:")) return url;
  const base = getApiBase();
  return `${base}${url.startsWith("/") ? "" : "/"}${url}`;
}

export default function AdminShowcasePage() {
  const [config, setConfig] = useState<ShowcaseConfigState | null>(null);
  const [feedbackCandidates, setFeedbackCandidates] = useState<FeedbackCandidate[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [uploadingId, setUploadingId] = useState<string | null>(null);
  const [promotingId, setPromotingId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<
    "sections" | "institutions" | "testimonials" | "maharashtra"
  >("institutions");

  const loadShowcase = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const res = await apiFetch("/admin/showcase");
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Failed to load showcase configuration");
      }
      setConfig(data.config);
      setFeedbackCandidates(data.feedback_candidates || []);
    } catch (err: any) {
      setError(err.message || "Error loading showcase configuration");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadShowcase();
  }, [loadShowcase]);

  const handleSave = async () => {
    if (!config) return;
    try {
      setSaving(true);
      setError(null);
      setSuccess(null);
      const res = await apiFetch("/admin/showcase", {
        method: "PUT",
        body: JSON.stringify(config),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Failed to save showcase configuration");
      }
      setConfig(data.config);
      setSuccess("Homepage showcase configuration saved and live.");
      setTimeout(() => setSuccess(null), 4000);
    } catch (err: any) {
      setError(err.message || "Failed to save configuration");
    } finally {
      setSaving(false);
    }
  };

  const handleUploadImage = async (
    file: File,
    onUrlReady: (url: string) => void,
    targetKey: string
  ) => {
    try {
      setUploadingId(targetKey);
      setError(null);
      const formData = new FormData();
      formData.append("file", file);
      const res = await apiFetch("/admin/showcase/upload-logo", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Failed to upload image");
      }
      onUrlReady(data.url);
      setSuccess("Image uploaded. Click 'Save Changes' to publish to homepage.");
    } catch (err: any) {
      setError(err.message || "Upload failed");
    } finally {
      setUploadingId(null);
    }
  };

  const moveSection = (index: number, delta: -1 | 1) => {
    if (!config) return;
    const sorted = [...config.sections].sort((a, b) => a.order - b.order);
    const targetIdx = index + delta;
    if (targetIdx < 0 || targetIdx >= sorted.length) return;
    const temp = sorted[index];
    sorted[index] = sorted[targetIdx];
    sorted[targetIdx] = temp;
    const reindexed = sorted.map((s, idx) => ({ ...s, order: idx + 1 }));
    setConfig({ ...config, sections: reindexed });
  };

  const toggleFeedbackApproval = async (fb: FeedbackCandidate) => {
    try {
      setPromotingId(fb.id);
      setError(null);
      const nextApproved = !fb.is_public_testimonial;
      const res = await apiFetch(`/admin/showcase/feedback/${fb.id}/promote`, {
        method: "POST",
        body: JSON.stringify({ approved: nextApproved }),
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || "Failed to update testimonial approval");
      }
      setFeedbackCandidates((prev) =>
        prev.map((item) =>
          item.id === fb.id ? { ...item, is_public_testimonial: data.is_public_testimonial } : item
        )
      );
      setSuccess(
        data.is_public_testimonial
          ? `Approved feedback from ${fb.name} as a Verified Educator Testimonial.`
          : `Removed ${fb.name} from Verified Testimonials.`
      );
    } catch (err: any) {
      setError(err.message || "Approval toggle failed");
    } finally {
      setPromotingId(null);
    }
  };

  const addInstitution = () => {
    if (!config) return;
    const nextOrder = config.institutions.length + 1;
    const newItem: ShowcaseInstitutionItem = {
      id: `inst-${Date.now()}`,
      name: "New Illustrative Institute",
      city: "Nagpur",
      district: "Nagpur",
      region: "Vidarbha, Maharashtra",
      institution_type: "Degree & Science College",
      status: "demo",
      logo_url: null,
      tagline: "Illustrative Institutional Profile",
      visible: true,
      display_order: nextOrder,
    };
    setConfig({ ...config, institutions: [newItem, ...config.institutions] });
  };

  const addTestimonial = () => {
    if (!config) return;
    const nextOrder = config.testimonials.length + 1;
    const newItem: ShowcaseTestimonialItem = {
      id: `testi-${Date.now()}`,
      educator_name: "Prof. New Educator",
      designation: "Department Coordinator",
      institution: "Campus Name",
      city: "Nagpur, Maharashtra",
      quote: "Share verified or clearly labelled sample educator feedback about TestoraQuiz.",
      avatar_url: null,
      rating: 5,
      status: "demo",
      source_feedback_id: null,
      visible: true,
      display_order: nextOrder,
    };
    setConfig({ ...config, testimonials: [newItem, ...config.testimonials] });
  };

  const addMaharashtraCity = () => {
    if (!config) return;
    const nextOrder = config.maharashtra_network.cities.length + 1;
    const newCity: MaharashtraNetworkCity = {
      city: "New Town",
      district: "District",
      tier: "Rural Outreach",
      focus: "Junior & Degree college assessment expansion",
      status: "target",
      visible: true,
      display_order: nextOrder,
    };
    setConfig({
      ...config,
      maharashtra_network: {
        ...config.maharashtra_network,
        cities: [...config.maharashtra_network.cities, newCity],
      },
    });
  };

  if (loading) {
    return (
      <div className="py-16 flex items-center justify-center">
        <div className="flex items-center gap-3 text-sm font-semibold text-slate-500">
          <RefreshCw className="w-4 h-4 animate-spin text-blue-600" />
          <span>Loading Social Proof &amp; Showcase Manager...</span>
        </div>
      </div>
    );
  }

  if (!config) {
    return (
      <div className="p-6 rounded-2xl bg-rose-50 dark:bg-rose-950/30 border border-rose-200 dark:border-rose-800 text-sm text-rose-700 dark:text-rose-300">
        {error || "Unable to load showcase settings."}
      </div>
    );
  }

  const orderedSections = [...config.sections].sort((a, b) => a.order - b.order);

  return (
    <div className="space-y-6 max-w-6xl">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-black text-slate-900 dark:text-white tracking-tight flex items-center gap-2">
            <Sparkles className="w-6 h-6 text-blue-600 dark:text-blue-400" />
            Homepage Social Proof &amp; Showcase Manager
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
            Manage institution logos, mark entries as demo/target/verified, approve genuine educator testimonials, and control homepage section visibility &amp; ordering.
          </p>
        </div>

        <button
          type="button"
          onClick={handleSave}
          disabled={saving}
          className="px-5 py-2.5 rounded-xl bg-[#1E3A8A] hover:bg-[#172E6E] disabled:opacity-60 text-white text-xs font-bold flex items-center gap-2 shadow-sm cursor-pointer shrink-0"
        >
          {saving ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Save className="w-4 h-4" />}
          <span>{saving ? "Saving..." : "Save Changes"}</span>
        </button>
      </div>

      {error && (
        <div className="p-3.5 rounded-xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-800 text-xs text-rose-700 dark:text-rose-300 flex items-center gap-2">
          <AlertCircle className="w-4 h-4 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {success && (
        <div className="p-3.5 rounded-xl bg-emerald-50 dark:bg-emerald-950/40 border border-emerald-200 dark:border-emerald-800 text-xs text-emerald-700 dark:text-emerald-300 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 shrink-0" />
          <span>{success}</span>
        </div>
      )}

      {/* Navigation Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-slate-200 dark:border-slate-800 pb-3">
        {[
          { id: "institutions", label: "Institutions & Logos", icon: Building2 },
          { id: "testimonials", label: "Educator Testimonials", icon: Quote },
          { id: "maharashtra", label: "Maharashtra Network", icon: Compass },
          { id: "sections", label: "Section Order & Visibility", icon: Layers },
        ].map((tab) => {
          const Icon = tab.icon;
          const active = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => setActiveTab(tab.id as any)}
              className={`px-3.5 py-2 rounded-xl text-xs font-bold flex items-center gap-1.5 transition-all cursor-pointer ${
                active
                  ? "bg-[#1E3A8A] text-white shadow-xs"
                  : "bg-white dark:bg-slate-900 text-slate-600 dark:text-slate-300 border border-slate-200 dark:border-slate-800 hover:bg-slate-50"
              }`}
            >
              <Icon className="w-3.5 h-3.5" />
              <span>{tab.label}</span>
            </button>
          );
        })}
      </div>

      {/* TAB 1: INSTITUTIONS */}
      {activeTab === "institutions" && (
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Mark fictional/preview profiles as <span className="font-bold">Demo</span> or <span className="font-bold">Target</span>. Only genuine onboarded partners should be marked <span className="font-bold text-emerald-600">Verified</span>.
            </p>
            <button
              type="button"
              onClick={addInstitution}
              className="px-3.5 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Add Institution</span>
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {config.institutions.map((inst, idx) => {
              const previewUrl = resolveLogoPreview(inst.logo_url);
              return (
                <div
                  key={inst.id}
                  className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3 shadow-xs"
                >
                  <div className="flex items-center justify-between gap-2">
                    <div className="flex items-center gap-2.5">
                      {previewUrl ? (
                        <img
                          src={previewUrl}
                          alt={inst.name}
                          className="w-10 h-10 rounded-lg object-contain border border-slate-200 bg-slate-50 p-1"
                        />
                      ) : (
                        <div className="w-10 h-10 rounded-lg bg-[#0B1B3D] text-white text-xs font-bold flex items-center justify-center">
                          IMG
                        </div>
                      )}
                      <label className="px-2.5 py-1.5 rounded-lg bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 text-xs font-semibold cursor-pointer inline-flex items-center gap-1">
                        <Upload className="w-3 h-3" />
                        <span>{uploadingId === inst.id ? "Uploading..." : "Upload Logo"}</span>
                        <input
                          type="file"
                          accept="image/png,image/jpeg,image/webp"
                          className="hidden"
                          onChange={(e) => {
                            const f = e.target.files?.[0];
                            if (f) {
                              handleUploadImage(
                                f,
                                (url) => {
                                  const next = [...config.institutions];
                                  next[idx] = { ...next[idx], logo_url: url };
                                  setConfig({ ...config, institutions: next });
                                },
                                inst.id
                              );
                            }
                          }}
                        />
                      </label>
                    </div>

                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], visible: !inst.visible };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 text-slate-500 hover:text-blue-600 cursor-pointer"
                        title={inst.visible ? "Hide" : "Show"}
                      >
                        {inst.visible ? <Eye className="w-3.5 h-3.5" /> : <EyeOff className="w-3.5 h-3.5" />}
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setConfig({
                            ...config,
                            institutions: config.institutions.filter((x) => x.id !== inst.id),
                          });
                        }}
                        className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 text-rose-500 hover:bg-rose-50 cursor-pointer"
                        title="Remove"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs">
                    <div className="sm:col-span-2">
                      <label className="text-[10px] font-bold uppercase text-slate-400">Institution Name</label>
                      <input
                        type="text"
                        value={inst.name}
                        onChange={(e) => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], name: e.target.value };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="w-full mt-0.5 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                      />
                    </div>
                    <div>
                      <label className="text-[10px] font-bold uppercase text-slate-400">City / Town</label>
                      <input
                        type="text"
                        list="maharashtra-cities-list"
                        value={inst.city}
                        onChange={(e) => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], city: e.target.value, district: e.target.value };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="w-full mt-0.5 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                      />
                    </div>
                    <div>
                      <label className="text-[10px] font-bold uppercase text-slate-400">Badge Status</label>
                      <select
                        value={inst.status}
                        onChange={(e) => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], status: e.target.value as any };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="w-full mt-0.5 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                      >
                        <option value="demo">Demo (Illustrative)</option>
                        <option value="target">Target Outreach</option>
                        <option value="verified">Verified Partner</option>
                      </select>
                    </div>
                    <div>
                      <label className="text-[10px] font-bold uppercase text-slate-400">Category / Type</label>
                      <input
                        type="text"
                        value={inst.institution_type}
                        onChange={(e) => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], institution_type: e.target.value };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="w-full mt-0.5 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                      />
                    </div>
                    <div>
                      <label className="text-[10px] font-bold uppercase text-slate-400">Order</label>
                      <input
                        type="number"
                        value={inst.display_order}
                        onChange={(e) => {
                          const next = [...config.institutions];
                          next[idx] = { ...next[idx], display_order: Number(e.target.value) || 0 };
                          setConfig({ ...config, institutions: next });
                        }}
                        className="w-full mt-0.5 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                      />
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
          <datalist id="maharashtra-cities-list">
            {MAHARASHTRA_CITIES.map((c) => (
              <option key={c} value={c} />
            ))}
          </datalist>
        </div>
      )}

      {/* TAB 2: TESTIMONIALS + FEEDBACK APPROVAL */}
      {activeTab === "testimonials" && (
        <div className="space-y-6">
          <div className="flex items-center justify-between">
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Edit illustrative sample testimonials below or approve genuine feedback submissions to display as Verified Educator Reviews.
            </p>
            <button
              type="button"
              onClick={addTestimonial}
              className="px-3.5 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Add Testimonial</span>
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {config.testimonials.map((t, idx) => (
              <div
                key={t.id}
                className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3 text-xs shadow-xs"
              >
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <select
                      value={t.status}
                      onChange={(e) => {
                        const next = [...config.testimonials];
                        next[idx] = { ...next[idx], status: e.target.value as any };
                        setConfig({ ...config, testimonials: next });
                      }}
                      className="px-2.5 py-1 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 font-bold"
                    >
                      <option value="demo">Sample / Demo</option>
                      <option value="verified">Verified</option>
                    </select>
                    <label className="px-2.5 py-1 rounded-lg bg-slate-100 dark:bg-slate-800 cursor-pointer inline-flex items-center gap-1 font-semibold">
                      <Upload className="w-3 h-3" />
                      <span>Avatar</span>
                      <input
                        type="file"
                        accept="image/png,image/jpeg,image/webp"
                        className="hidden"
                        onChange={(e) => {
                          const f = e.target.files?.[0];
                          if (f) {
                            handleUploadImage(
                              f,
                              (url) => {
                                const next = [...config.testimonials];
                                next[idx] = { ...next[idx], avatar_url: url };
                                setConfig({ ...config, testimonials: next });
                              },
                              t.id
                            );
                          }
                        }}
                      />
                    </label>
                  </div>
                  <div className="flex items-center gap-1.5">
                    <button
                      type="button"
                      onClick={() => {
                        const next = [...config.testimonials];
                        next[idx] = { ...next[idx], visible: !t.visible };
                        setConfig({ ...config, testimonials: next });
                      }}
                      className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 cursor-pointer"
                    >
                      {t.visible ? <Eye className="w-3.5 h-3.5" /> : <EyeOff className="w-3.5 h-3.5" />}
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        setConfig({
                          ...config,
                          testimonials: config.testimonials.filter((x) => x.id !== t.id),
                        });
                      }}
                      className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 text-rose-500 cursor-pointer"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-2.5">
                  <input
                    type="text"
                    placeholder="Educator Name"
                    value={t.educator_name}
                    onChange={(e) => {
                      const next = [...config.testimonials];
                      next[idx] = { ...next[idx], educator_name: e.target.value };
                      setConfig({ ...config, testimonials: next });
                    }}
                    className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                  />
                  <input
                    type="text"
                    placeholder="Designation"
                    value={t.designation}
                    onChange={(e) => {
                      const next = [...config.testimonials];
                      next[idx] = { ...next[idx], designation: e.target.value };
                      setConfig({ ...config, testimonials: next });
                    }}
                    className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                  />
                  <input
                    type="text"
                    placeholder="Institution"
                    value={t.institution}
                    onChange={(e) => {
                      const next = [...config.testimonials];
                      next[idx] = { ...next[idx], institution: e.target.value };
                      setConfig({ ...config, testimonials: next });
                    }}
                    className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                  />
                  <input
                    type="text"
                    placeholder="City"
                    value={t.city}
                    onChange={(e) => {
                      const next = [...config.testimonials];
                      next[idx] = { ...next[idx], city: e.target.value };
                      setConfig({ ...config, testimonials: next });
                    }}
                    className="px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                  />
                  <textarea
                    rows={3}
                    value={t.quote}
                    onChange={(e) => {
                      const next = [...config.testimonials];
                      next[idx] = { ...next[idx], quote: e.target.value };
                      setConfig({ ...config, testimonials: next });
                    }}
                    className="col-span-2 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                  />
                </div>
              </div>
            ))}
          </div>

          {/* Real Feedback Approval Queue */}
          <div className="p-5 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3">
            <h2 className="text-sm font-bold text-slate-900 dark:text-white flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-emerald-600" />
              <span>Promote Submitted User Feedback to Verified Testimonials</span>
            </h2>
            {feedbackCandidates.length === 0 ? (
              <p className="text-xs text-slate-500">
                No educator feedback submissions found yet. Once users submit reviews via the Feedback modal, you can verify and publish them here with one click.
              </p>
            ) : (
              <div className="space-y-2.5">
                {feedbackCandidates.map((fb) => (
                  <div
                    key={fb.id}
                    className="p-3 rounded-xl bg-slate-50 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
                  >
                    <div className="space-y-0.5 text-xs">
                      <div className="font-bold text-slate-900 dark:text-white">
                        {fb.name} <span className="text-slate-400 font-normal">({fb.feedback_code})</span>
                      </div>
                      <p className="text-slate-600 dark:text-slate-300 line-clamp-2">{fb.message}</p>
                    </div>
                    <button
                      type="button"
                      disabled={promotingId === fb.id}
                      onClick={() => toggleFeedbackApproval(fb)}
                      className={`px-3 py-1.5 rounded-lg text-xs font-bold shrink-0 cursor-pointer ${
                        fb.is_public_testimonial
                          ? "bg-emerald-600 text-white"
                          : "bg-white dark:bg-slate-900 border border-slate-300 dark:border-slate-700 text-slate-700 dark:text-slate-200"
                      }`}
                    >
                      {fb.is_public_testimonial ? "Verified & Published" : "Approve as Verified"}
                    </button>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      )}

      {/* TAB 3: MAHARASHTRA OUTREACH NETWORK */}
      {activeTab === "maharashtra" && (
        <div className="space-y-4">
          <div className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-3 text-xs">
            <div>
              <label className="text-[10px] font-bold uppercase text-slate-400">Section Badge Label</label>
              <input
                type="text"
                value={config.maharashtra_network.badge_label}
                onChange={(e) =>
                  setConfig({
                    ...config,
                    maharashtra_network: {
                      ...config.maharashtra_network,
                      badge_label: e.target.value,
                    },
                  })
                }
                className="w-full mt-0.5 px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
              />
            </div>
            <div>
              <label className="text-[10px] font-bold uppercase text-slate-400">Heading</label>
              <input
                type="text"
                value={config.maharashtra_network.heading}
                onChange={(e) =>
                  setConfig({
                    ...config,
                    maharashtra_network: {
                      ...config.maharashtra_network,
                      heading: e.target.value,
                    },
                  })
                }
                className="w-full mt-0.5 px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
              />
            </div>
            <div>
              <label className="text-[10px] font-bold uppercase text-slate-400">Subheading</label>
              <textarea
                rows={2}
                value={config.maharashtra_network.subheading}
                onChange={(e) =>
                  setConfig({
                    ...config,
                    maharashtra_network: {
                      ...config.maharashtra_network,
                      subheading: e.target.value,
                    },
                  })
                }
                className="w-full mt-0.5 px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
              />
            </div>
          </div>

          <div className="flex justify-end">
            <button
              type="button"
              onClick={addMaharashtraCity}
              className="px-3.5 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Add City / Outreach Node</span>
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
            {config.maharashtra_network.cities.map((c, idx) => (
              <div
                key={`${c.city}-${idx}`}
                className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 space-y-2.5 text-xs"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-1.5 font-bold text-[#0B1B3D] dark:text-white">
                    <MapPin className="w-3.5 h-3.5 text-blue-600" />
                    <span>{c.city}</span>
                  </div>
                  <div className="flex items-center gap-1">
                    <button
                      type="button"
                      onClick={() => {
                        const next = [...config.maharashtra_network.cities];
                        next[idx] = { ...next[idx], visible: !c.visible };
                        setConfig({
                          ...config,
                          maharashtra_network: { ...config.maharashtra_network, cities: next },
                        });
                      }}
                      className="p-1 rounded border border-slate-200 dark:border-slate-700 cursor-pointer"
                    >
                      {c.visible ? <Eye className="w-3.5 h-3.5" /> : <EyeOff className="w-3.5 h-3.5" />}
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        const next = config.maharashtra_network.cities.filter((_, i) => i !== idx);
                        setConfig({
                          ...config,
                          maharashtra_network: { ...config.maharashtra_network, cities: next },
                        });
                      }}
                      className="p-1 rounded border border-slate-200 dark:border-slate-700 text-rose-500 cursor-pointer"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>
                <input
                  type="text"
                  value={c.city}
                  onChange={(e) => {
                    const next = [...config.maharashtra_network.cities];
                    next[idx] = { ...next[idx], city: e.target.value, district: e.target.value };
                    setConfig({
                      ...config,
                      maharashtra_network: { ...config.maharashtra_network, cities: next },
                    });
                  }}
                  className="w-full px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                />
                <select
                  value={c.status}
                  onChange={(e) => {
                    const next = [...config.maharashtra_network.cities];
                    next[idx] = { ...next[idx], status: e.target.value as any };
                    setConfig({
                      ...config,
                      maharashtra_network: { ...config.maharashtra_network, cities: next },
                    });
                  }}
                  className="w-full px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                >
                  <option value="target">Target Outreach</option>
                  <option value="demo">Demo Blueprint</option>
                  <option value="verified">Active / Verified</option>
                </select>
                <textarea
                  rows={2}
                  value={c.focus}
                  onChange={(e) => {
                    const next = [...config.maharashtra_network.cities];
                    next[idx] = { ...next[idx], focus: e.target.value };
                    setConfig({
                      ...config,
                      maharashtra_network: { ...config.maharashtra_network, cities: next },
                    });
                  }}
                  className="w-full px-2.5 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800"
                />
              </div>
            ))}
          </div>
        </div>
      )}

      {/* TAB 4: SECTION VISIBILITY & ORDERING */}
      {activeTab === "sections" && (
        <div className="space-y-3">
          {orderedSections.map((sec, idx) => (
            <div
              key={sec.key}
              className="p-4 rounded-2xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex items-center justify-between gap-4"
            >
              <div className="space-y-0.5">
                <div className="text-sm font-bold text-slate-900 dark:text-white flex items-center gap-2">
                  <span className="px-2 py-0.5 rounded-md bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 text-xs font-mono">
                    #{sec.order}
                  </span>
                  <span>{sec.title}</span>
                </div>
                <div className="text-[11px] text-slate-500 font-mono">{sec.key}</div>
              </div>

              <div className="flex items-center gap-2">
                <button
                  type="button"
                  disabled={idx === 0}
                  onClick={() => moveSection(idx, -1)}
                  className="p-2 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-40 cursor-pointer"
                  title="Move Up"
                >
                  <ArrowUp className="w-3.5 h-3.5" />
                </button>
                <button
                  type="button"
                  disabled={idx === orderedSections.length - 1}
                  onClick={() => moveSection(idx, 1)}
                  className="p-2 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-40 cursor-pointer"
                  title="Move Down"
                >
                  <ArrowDown className="w-3.5 h-3.5" />
                </button>
                <button
                  type="button"
                  onClick={() => {
                    const next = config.sections.map((item) =>
                      item.key === sec.key ? { ...item, visible: !item.visible } : item
                    );
                    setConfig({ ...config, sections: next });
                  }}
                  className={`px-3 py-1.5 rounded-xl text-xs font-bold flex items-center gap-1.5 cursor-pointer ${
                    sec.visible
                      ? "bg-emerald-600 text-white"
                      : "bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300"
                  }`}
                >
                  {sec.visible ? <Eye className="w-3.5 h-3.5" /> : <EyeOff className="w-3.5 h-3.5" />}
                  <span>{sec.visible ? "Visible" : "Hidden"}</span>
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
