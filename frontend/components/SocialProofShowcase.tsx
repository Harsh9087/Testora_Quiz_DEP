"use client";

import React, { useMemo, useState } from "react";
import Link from "next/link";
import {
  Building2,
  MapPin,
  Quote,
  Star,
  ShieldCheck,
  Sparkles,
  Compass,
  Pause,
  Play,
  ArrowRight,
  Wifi,
  FileCheck2,
  Languages,
} from "lucide-react";
import { getApiBase } from "@/lib/api";
import type { PlatformStats } from "./PlatformActivitySection";

export interface ShowcaseSectionConfig {
  key: "institution_network" | "platform_statistics" | "educator_testimonials" | "maharashtra_network";
  title: string;
  visible: boolean;
  order: number;
}

export interface ShowcaseInstitutionItem {
  id: string;
  name: string;
  city: string;
  district: string;
  region: string;
  institution_type: string;
  status: "demo" | "target" | "verified";
  logo_url?: string | null;
  tagline: string;
  visible: boolean;
  display_order: number;
}

export interface ShowcaseTestimonialItem {
  id: string;
  educator_name: string;
  designation: string;
  institution: string;
  city: string;
  quote: string;
  avatar_url?: string | null;
  rating: number;
  status: "demo" | "verified";
  source_feedback_id?: string | null;
  visible: boolean;
  display_order: number;
}

export interface MaharashtraNetworkCity {
  city: string;
  district: string;
  tier: string;
  focus: string;
  status: "target" | "demo" | "verified";
  visible: boolean;
  display_order: number;
}

export interface MaharashtraNetworkConfig {
  badge_label: string;
  heading: string;
  subheading: string;
  cities: MaharashtraNetworkCity[];
}

export interface SocialProofPayload {
  sections: ShowcaseSectionConfig[];
  institutions: ShowcaseInstitutionItem[];
  testimonials: ShowcaseTestimonialItem[];
  has_verified_testimonials?: boolean;
  maharashtra_network: MaharashtraNetworkConfig;
  stats?: PlatformStats | null;
}

interface SocialProofShowcaseProps {
  data?: SocialProofPayload | null;
  stats?: PlatformStats | null;
  part?: "top" | "comments" | "all";
}

function resolveMediaUrl(url?: string | null): string | null {
  if (!url || typeof url !== "string" || !url.trim()) return null;
  if (url.startsWith("http://") || url.startsWith("https://") || url.startsWith("data:")) {
    return url;
  }
  const base = getApiBase();
  return `${base}${url.startsWith("/") ? "" : "/"}${url}`;
}

function getInitials(name: string): string {
  const words = name
    .replace(/\(.*?\)/g, "")
    .trim()
    .split(/\s+/)
    .filter(Boolean);
  if (words.length === 0) return "TQ";
  if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
  return `${words[0][0]}${words[1][0]}`.toUpperCase();
}

function StatusBadge({ status }: { status: "demo" | "target" | "verified" }) {
  if (status === "verified") {
    return (
      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-50 dark:bg-emerald-950/70 text-emerald-700 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800/70">
        <ShieldCheck className="w-3 h-3" />
        <span>Verified</span>
      </span>
    );
  }
  if (status === "target") {
    return (
      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-blue-50 dark:bg-blue-950/70 text-[#1E3A8A] dark:text-blue-300 border border-blue-200 dark:border-blue-800/70">
        <Compass className="w-3 h-3" />
        <span>Outreach Target</span>
      </span>
    );
  }
  return null;
}

export default function SocialProofShowcase({ data, stats, part = "all" }: SocialProofShowcaseProps) {
  const [marqueePaused, setMarqueePaused] = useState(false);
  const [commentsPaused, setCommentsPaused] = useState(false);
  const [activeCity, setActiveCity] = useState<string>("Chandigarh");

  const effectiveStats = data?.stats || stats || null;
  const sections = useMemo<ShowcaseSectionConfig[]>(() => {
    if (data?.sections && data.sections.length > 0) {
      return [...data.sections].filter((s) => s.visible).sort((a, b) => a.order - b.order);
    }
    return [
      { key: "institution_network", title: "Our Institution Network", visible: true, order: 1 },
      { key: "educator_testimonials", title: "Educator Perspectives & Testimonials", visible: true, order: 2 },
      { key: "maharashtra_network", title: "Pan-India Education Outreach Network", visible: true, order: 3 },
    ];
  }, [data]);

  const institutions = useMemo(() => data?.institutions ?? [], [data]);
  const testimonials = useMemo(() => data?.testimonials ?? [], [data]);
  const maharashtra = data?.maharashtra_network;

  const selectedCityObj = useMemo(() => {
    const list = maharashtra?.cities ?? [];
    return list.find((c) => c.city === activeCity) || list[0] || null;
  }, [maharashtra, activeCity]);

  const renderInstitutionNetwork = () => {
    if (institutions.length === 0) return null;
    const marqueeList = [...institutions, ...institutions];
    const hasVerifiedInst = institutions.some((i) => i.status === "verified");

    return (
      <section
        id="institution-network"
        className="relative overflow-hidden py-10 md:py-14 bg-[#F8FAFC] dark:bg-[#070D1B] border-b border-slate-200/80 dark:border-slate-800/80"
      >
        <div className="max-w-[1240px] mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
          <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
            <div className="space-y-2 max-w-2xl">
              <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white dark:bg-[#0D1830] border border-blue-200 dark:border-blue-800 text-[#1E3A8A] dark:text-blue-300 text-xs font-bold shadow-2xs">
                <Building2 className="w-3.5 h-3.5 text-[#2563EB]" />
                <span>
                  {hasVerifiedInst
                    ? "Our Institution Network"
                    : "All-India Institution Network"}
                </span>
              </div>
              <h2 className="text-2xl sm:text-3xl font-black tracking-tight text-[#0B1B3D] dark:text-white">
                Designed for Colleges &amp; Campuses{" "}
                <span className="text-[#2563EB] dark:text-blue-400">Across All of India</span>
              </h2>
              <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400 leading-relaxed">
                Supporting schools, colleges, coaching institutes, and universities nationwide with structured AI assessments and department workflows.
              </p>
            </div>

            <div className="flex items-center gap-2 self-start md:self-auto">
              <button
                type="button"
                onClick={() => setMarqueePaused((prev) => !prev)}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-xs font-semibold text-[#1E3A8A] dark:text-slate-200 hover:bg-blue-50 dark:hover:bg-slate-800 transition-colors cursor-pointer shadow-2xs"
              >
                {marqueePaused ? (
                  <>
                    <Play className="w-3.5 h-3.5" />
                    <span>Resume Scroll</span>
                  </>
                ) : (
                  <>
                    <Pause className="w-3.5 h-3.5" />
                    <span>Pause Scroll</span>
                  </>
                )}
              </button>
            </div>
          </div>
        </div>

        {/* Horizontal Scrolling Logo Carousel */}
        <div className="relative mt-7 overflow-hidden">
          <div className="pointer-events-none absolute inset-y-0 left-0 w-10 sm:w-20 bg-gradient-to-r from-[#F8FAFC] dark:from-[#070D1B] to-transparent z-10" />
          <div className="pointer-events-none absolute inset-y-0 right-0 w-10 sm:w-20 bg-gradient-to-l from-[#F8FAFC] dark:from-[#070D1B] to-transparent z-10" />

          <div
            className={`testora-marquee-track flex gap-4 sm:gap-5 px-4 ${
              marqueePaused ? "testora-marquee-paused" : ""
            }`}
          >
            {marqueeList.map((inst, idx) => {
              const resolvedLogo = resolveMediaUrl(inst.logo_url);
              return (
                <div
                  key={`${inst.id}-${idx}`}
                  className="w-[270px] sm:w-[300px] shrink-0 rounded-2xl bg-white dark:bg-[#0D1830] border border-slate-200 dark:border-slate-800 hover:border-[#2563EB]/60 p-4 shadow-xs hover:shadow-md transition-all flex flex-col justify-between gap-3"
                >
                  <div className="flex items-start justify-between gap-3">
                    <div className="flex items-center gap-3 min-w-0">
                      {resolvedLogo ? (
                        <img
                          src={resolvedLogo}
                          alt={`${inst.name} logo`}
                          className="w-11 h-11 rounded-xl object-contain bg-slate-50 dark:bg-slate-900 border border-slate-200 dark:border-slate-700 p-1 shrink-0"
                        />
                      ) : (
                        <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-[#0B1B3D] to-[#1E3A8A] text-white font-black text-xs flex items-center justify-center shrink-0 shadow-xs">
                          {getInitials(inst.name)}
                        </div>
                      )}
                      <div className="min-w-0">
                        <h3 className="text-xs sm:text-sm font-bold text-[#0B1B3D] dark:text-white leading-snug line-clamp-2">
                          {inst.name}
                        </h3>
                        <div className="text-[11px] text-slate-500 dark:text-slate-400 flex items-center gap-1 mt-0.5">
                          <MapPin className="w-3 h-3 text-[#2563EB] shrink-0" />
                          <span className="truncate">
                            {inst.city}, {inst.region && !/vidarbha|maharashtra/i.test(inst.region) ? inst.region : "India"}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>

                  <div className="pt-2 border-t border-slate-100 dark:border-slate-800/80 flex items-center justify-between gap-2">
                    <span className="text-[11px] font-medium text-slate-500 dark:text-slate-400 truncate">
                      {inst.institution_type}
                    </span>
                    <StatusBadge status={inst.status} />
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>
    );
  };

  const renderEducatorTestimonials = () => {
    if (testimonials.length === 0) return null;
    const hasVerified = Boolean(data?.has_verified_testimonials);
    const scrollingComments =
      testimonials.length >= 2 ? [...testimonials, ...testimonials] : testimonials;

    return (
      <section
        id="testimonials"
        className="relative overflow-hidden py-10 md:py-14 bg-[#F8FAFC] dark:bg-[#080E1E] border-b border-slate-200/80 dark:border-slate-800/80"
      >
        <div className="max-w-[1240px] mx-auto px-4 sm:px-6 lg:px-8 space-y-4">
          <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-3">
            <div className="space-y-1.5 max-w-xl">
              <div className="inline-flex items-center gap-1.5 text-xs font-semibold text-[#2563EB] dark:text-blue-400">
                <Quote className="w-3.5 h-3.5" />
                <span>{hasVerified ? "Verified Community Feedback" : "Community & Educator Reviews"}</span>
              </div>
              <h2 className="text-xl sm:text-2xl font-bold tracking-tight text-[#0B1B3D] dark:text-white">
                What Educators &amp; Learners Say
              </h2>
              <p className="text-xs sm:text-sm text-slate-600 dark:text-slate-400">
                Simple, genuine feedback shared by teachers, coordinators, and students using Testora Quiz.
              </p>
            </div>

            {testimonials.length >= 2 && (
              <button
                type="button"
                onClick={() => setCommentsPaused((prev) => !prev)}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-700 text-xs font-medium text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-800 cursor-pointer self-start sm:self-auto"
              >
                {commentsPaused ? (
                  <>
                    <Play className="w-3.5 h-3.5" />
                    <span>Resume Scroll</span>
                  </>
                ) : (
                  <>
                    <Pause className="w-3.5 h-3.5" />
                    <span>Pause Scroll</span>
                  </>
                )}
              </button>
            )}
          </div>
        </div>

        {/* Horizontally Scrolling Simple Comment Cards */}
        <div className="relative mt-6 overflow-hidden">
          <div className="pointer-events-none absolute inset-y-0 left-0 w-8 sm:w-16 bg-gradient-to-r from-[#F8FAFC] dark:from-[#080E1E] to-transparent z-10" />
          <div className="pointer-events-none absolute inset-y-0 right-0 w-8 sm:w-16 bg-gradient-to-l from-[#F8FAFC] dark:from-[#080E1E] to-transparent z-10" />

          <div
            className={`${
              testimonials.length >= 2
                ? `testora-marquee-track flex gap-4 px-4 ${commentsPaused ? "testora-marquee-paused" : ""}`
                : "max-w-[1240px] mx-auto px-4 flex flex-wrap justify-center gap-4"
            }`}
          >
            {scrollingComments.map((item, idx) => {
              const avatarSrc = resolveMediaUrl(item.avatar_url);
              const cleanDesignation = (item.designation || "").replace(/\s*\(Sample Profile\)\s*/gi, "").trim();
              const cleanCity = /vidarbha|maharashtra/i.test(item.city || "") ? "India" : item.city;

              return (
                <article
                  key={`${item.id}-${idx}`}
                  className="w-[285px] sm:w-[340px] shrink-0 rounded-xl bg-white dark:bg-[#0D1830] border border-slate-200 dark:border-slate-800 p-4 sm:p-5 flex flex-col justify-between gap-4 shadow-2xs"
                >
                  <div className="space-y-2.5">
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-0.5 text-amber-500" aria-label={`${item.rating} out of 5 stars`}>
                        {Array.from({ length: Math.min(5, Math.max(1, item.rating || 5)) }).map((_, i) => (
                          <Star key={i} className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
                        ))}
                      </div>
                      {item.status === "verified" && <StatusBadge status="verified" />}
                    </div>

                    <p className="text-xs sm:text-sm text-slate-700 dark:text-slate-200 leading-relaxed line-clamp-4">
                      &ldquo;{item.quote}&rdquo;
                    </p>
                  </div>

                  <div className="pt-3 border-t border-slate-100 dark:border-slate-800 flex items-center gap-2.5">
                    {avatarSrc ? (
                      <img
                        src={avatarSrc}
                        alt={item.educator_name}
                        className="w-9 h-9 rounded-full object-cover border border-slate-200 dark:border-slate-700 shrink-0"
                      />
                    ) : (
                      <div className="w-9 h-9 rounded-full bg-[#1E3A8A] text-white font-semibold text-xs flex items-center justify-center shrink-0">
                        {getInitials(item.educator_name)}
                      </div>
                    )}
                    <div className="min-w-0">
                      <div className="text-xs sm:text-sm font-semibold text-[#0B1B3D] dark:text-white truncate">
                        {item.educator_name}
                      </div>
                      <div className="text-[11px] text-slate-500 dark:text-slate-400 truncate">
                        {cleanDesignation ? `${cleanDesignation} • ` : ""}
                        {cleanCity}
                      </div>
                    </div>
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </section>
    );
  };

  const renderMaharashtraNetwork = () => {
    if (!maharashtra || !maharashtra.cities || maharashtra.cities.length === 0) return null;

    const rawBadge = maharashtra.badge_label || "";
    const badgeLabel = /vidarbha|maharashtra/i.test(rawBadge)
      ? "Pan-India Platform • Campuses Across All States"
      : rawBadge || "Pan-India Platform • Campuses Across All States";

    const rawHeading = maharashtra.heading || "";
    const headingText = /vidarbha|maharashtra/i.test(rawHeading)
      ? "Built for Colleges, Coaching Institutes & Campuses All Over India"
      : rawHeading;

    const rawSubheading = maharashtra.subheading || "";
    const subheadingText = /vidarbha|maharashtra/i.test(rawSubheading)
      ? "Designed for educational communities across metros, tier-2 cities, and emerging towns across India—bringing AI assessment workflows everywhere."
      : rawSubheading;

    return (
      <section
        id="pan-india-network"
        className="relative overflow-hidden py-12 md:py-16 bg-gradient-to-br from-[#071430] via-[#0E2352] to-[#173679] text-white border-b border-blue-900/60"
      >
        {/* Subtle Dot Matrix */}
        <div
          className="absolute inset-0 bg-[radial-gradient(#60A5FA_1px,transparent_1px)] [background-size:24px_24px] opacity-15 pointer-events-none"
          aria-hidden="true"
        />

        <div className="relative z-10 max-w-[1240px] mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
          <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
            <div className="space-y-3 max-w-2xl">
              <div className="inline-flex items-center gap-2 px-3.5 py-1 rounded-full bg-white/10 border border-white/20 text-blue-200 text-xs font-bold backdrop-blur-xs">
                <Compass className="w-3.5 h-3.5 text-sky-300" />
                <span>{badgeLabel}</span>
              </div>

              <h2 className="text-2xl sm:text-3xl lg:text-[38px] font-black tracking-tight leading-tight text-white">
                {headingText}
              </h2>

              <p className="text-xs sm:text-sm text-blue-100/90 leading-relaxed">
                {subheadingText}
              </p>
            </div>

            <div className="rounded-2xl bg-white/10 border border-white/15 px-4 py-3 backdrop-blur-xs text-xs text-blue-100 max-w-sm">
              <div className="font-bold text-white flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5 text-sky-300" />
                <span>Pan-India Outreach Transparency</span>
              </div>
              <p className="mt-1 text-[11px] leading-relaxed text-blue-100/85">
                These cities represent our nationwide outreach roadmap across India—not claimed partner deployments.
              </p>
            </div>
          </div>

          {/* City Selector Grid + Selected Regional Blueprint Card */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
            <div className="lg:col-span-7 grid grid-cols-2 sm:grid-cols-3 gap-3">
              {maharashtra.cities.map((c) => {
                const isSelected = selectedCityObj?.city === c.city;
                return (
                  <button
                    key={c.city}
                    type="button"
                    onClick={() => setActiveCity(c.city)}
                    className={`rounded-2xl p-3.5 text-left transition-all cursor-pointer border flex flex-col justify-between gap-2 ${
                      isSelected
                        ? "bg-white text-[#0B1B3D] border-white shadow-xl scale-[1.01]"
                        : "bg-white/8 hover:bg-white/14 text-white border-white/15"
                    }`}
                  >
                    <div className="flex items-center justify-between gap-2">
                      <span className="text-sm font-extrabold tracking-tight">{c.city}</span>
                      <MapPin
                        className={`w-3.5 h-3.5 shrink-0 ${
                          isSelected ? "text-[#2563EB]" : "text-sky-300"
                        }`}
                      />
                    </div>
                    <div className="space-y-1">
                      <div
                        className={`text-[11px] font-semibold ${
                          isSelected ? "text-[#2563EB]" : "text-blue-200"
                        }`}
                      >
                        {c.tier}
                      </div>
                      <div
                        className={`text-[10px] line-clamp-1 ${
                          isSelected ? "text-slate-500" : "text-blue-100/75"
                        }`}
                      >
                        {c.status === "verified" ? "Active Campus" : "Target Outreach"}
                      </div>
                    </div>
                  </button>
                );
              })}
            </div>

            <div className="lg:col-span-5 rounded-3xl bg-white text-[#0B1B3D] p-6 sm:p-7 shadow-2xl flex flex-col justify-between gap-5">
              {selectedCityObj && (
                <div className="space-y-4">
                  <div className="flex items-center justify-between gap-2">
                    <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-blue-50 text-[#1E3A8A] border border-blue-200 text-xs font-bold">
                      <MapPin className="w-3.5 h-3.5 text-[#2563EB]" />
                      <span>{selectedCityObj.district} District • {selectedCityObj.tier}</span>
                    </span>
                    <StatusBadge status={selectedCityObj.status} />
                  </div>

                  <div>
                    <h3 className="text-xl sm:text-2xl font-black text-[#0B1B3D]">
                      {selectedCityObj.city} Outreach Focus
                    </h3>
                    <p className="text-xs sm:text-sm text-slate-600 mt-1.5 leading-relaxed">
                      {selectedCityObj.focus}
                    </p>
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5 pt-2">
                    <div className="rounded-xl bg-[#F8FAFC] border border-slate-200 p-3 space-y-1">
                      <Wifi className="w-4 h-4 text-[#2563EB]" />
                      <div className="text-xs font-bold text-[#0B1B3D]">Low-Bandwidth</div>
                      <p className="text-[11px] text-slate-500">Lightweight quiz delivery for tehsils</p>
                    </div>
                    <div className="rounded-xl bg-[#F8FAFC] border border-slate-200 p-3 space-y-1">
                      <FileCheck2 className="w-4 h-4 text-[#1E3A8A]" />
                      <div className="text-xs font-bold text-[#0B1B3D]">Print Fallback</div>
                      <p className="text-[11px] text-slate-500">Offline PDF papers with keys</p>
                    </div>
                    <div className="rounded-xl bg-[#F8FAFC] border border-slate-200 p-3 space-y-1">
                      <Languages className="w-4 h-4 text-emerald-600" />
                      <div className="text-xs font-bold text-[#0B1B3D]">Accessible UI</div>
                      <p className="text-[11px] text-slate-500">Mobile-friendly student entry</p>
                    </div>
                  </div>
                </div>
              )}

              <div className="pt-4 border-t border-slate-200 flex flex-wrap items-center justify-between gap-3">
                <span className="text-xs text-slate-500 font-medium">
                  Representing a college or coaching institute?
                </span>
                <Link
                  href="/login?mode=signup&role=teacher"
                  className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-[#1E3A8A] hover:bg-[#172E6E] text-white text-xs font-bold transition-colors shadow-sm"
                >
                  <span>Start Pilot Onboarding</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </Link>
              </div>
            </div>
          </div>
        </div>
      </section>
    );
  };

  return (
    <>
      {sections.map((section) => {
        if (section.key === "institution_network") {
          if (part === "comments") return null;
          return <React.Fragment key={section.key}>{renderInstitutionNetwork()}</React.Fragment>;
        }
        if (section.key === "platform_statistics") {
          return null;
        }
        if (section.key === "educator_testimonials") {
          if (part === "top") return null;
          return <React.Fragment key={section.key}>{renderEducatorTestimonials()}</React.Fragment>;
        }
        if (section.key === "maharashtra_network") {
          return null;
        }
        return null;
      })}
    </>
  );
}
