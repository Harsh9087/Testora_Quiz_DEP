"use client";

import React, { useEffect, useState, useCallback } from "react";
import {
  Search,
  ChevronLeft,
  ChevronRight,
  ArrowUpRight,
  ArrowDownRight,
  Receipt,
  Download,
  ExternalLink,
  Coins,
  RefreshCw,
  X,
  CheckCircle2,
  Clock,
  XCircle,
  Loader2,
} from "lucide-react";
import { apiFetch } from "@/lib/api";
import { useAuthStore } from "@/store/authStore";
import { downloadInvoicePdf, buildPrintableInvoiceUrl } from "@/lib/invoiceDownload";

interface PaymentOrderItem {
  id: string;
  user_id: string;
  user_name: string;
  user_email: string;
  user_role: string;
  order_type: string;
  plan_id?: string | null;
  plan_name: string;
  exam_id?: string | null;
  exam_name?: string | null;
  amount_inr: number;
  subtotal_inr: number;
  tax_inr: number;
  currency: string;
  credits_added: number;
  status: string;
  invoice_number?: string | null;
  razorpay_order_id?: string | null;
  razorpay_payment_id?: string | null;
  created_at?: string | null;
}

interface PaymentSummary {
  total_revenue_inr: number;
  total_paid_orders: number;
  avg_order_value_inr: number;
}

interface TransactionItem {
  id: string;
  user_id: string;
  user_email: string;
  user_name: string;
  transaction_type: string;
  amount_credits: number;
  balance_after: number;
  description: string;
  created_at: string;
}

type BillingTab = "payments" | "ledger";

export default function AdminCreditsPage() {
  const { token } = useAuthStore();
  const [activeTab, setActiveTab] = useState<BillingTab>("payments");

  // Shared user filter from URL (?user_id=...&user_name=...)
  const [userIdFilter, setUserIdFilter] = useState("");
  const [userNameFilter, setUserNameFilter] = useState("");
  const [paramsReady, setParamsReady] = useState(false);

  // Payments & Bills State
  const [orders, setOrders] = useState<PaymentOrderItem[]>([]);
  const [ordersTotal, setOrdersTotal] = useState(0);
  const [ordersPage, setOrdersPage] = useState(1);
  const [ordersTotalPages, setOrdersTotalPages] = useState(1);
  const [summary, setSummary] = useState<PaymentSummary>({
    total_revenue_inr: 0,
    total_paid_orders: 0,
    avg_order_value_inr: 0,
  });
  const [ordersLoading, setOrdersLoading] = useState(true);
  const [ordersError, setOrdersError] = useState<string | null>(null);
  const [orderSearch, setOrderSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState("");
  const [roleFilter, setRoleFilter] = useState("");
  const [downloadingId, setDownloadingId] = useState<string | null>(null);
  const [downloadError, setDownloadError] = useState<string | null>(null);

  // Credit Ledger State
  const [transactions, setTransactions] = useState<TransactionItem[]>([]);
  const [txTotal, setTxTotal] = useState(0);
  const [txPage, setTxPage] = useState(1);
  const [txLoading, setTxLoading] = useState(true);
  const [txError, setTxError] = useState<string | null>(null);
  const [txSearch, setTxSearch] = useState("");
  const [typeFilter, setTypeFilter] = useState("");

  const pageSize = 25;

  useEffect(() => {
    if (typeof window !== "undefined") {
      const sp = new URLSearchParams(window.location.search);
      const uid = sp.get("user_id") || "";
      const uname = sp.get("user_name") || "";
      const tabParam = sp.get("tab");
      if (uid) setUserIdFilter(uid);
      if (uname) setUserNameFilter(uname);
      if (tabParam === "ledger") setActiveTab("ledger");
    }
    setParamsReady(true);
  }, []);

  const fetchPaymentOrders = useCallback(async () => {
    if (!paramsReady) return;
    try {
      setOrdersLoading(true);
      setOrdersError(null);
      const params = new URLSearchParams({
        page: ordersPage.toString(),
        page_size: pageSize.toString(),
      });
      if (orderSearch.trim()) params.set("search", orderSearch.trim());
      if (statusFilter) params.set("status", statusFilter);
      if (roleFilter) params.set("user_role", roleFilter);
      if (userIdFilter) params.set("user_id", userIdFilter);

      const res = await apiFetch(`/admin/payments?${params.toString()}`);
      if (!res.ok) throw new Error(`Failed to fetch billing orders (${res.status}).`);
      const data = await res.json();
      setOrders(data.items || []);
      setOrdersTotal(data.total || 0);
      setOrdersTotalPages(Math.max(1, data.total_pages || 1));
      if (data.summary) setSummary(data.summary);
    } catch (err: any) {
      setOrdersError(err.message || "Failed to load payment invoices.");
    } finally {
      setOrdersLoading(false);
    }
  }, [paramsReady, ordersPage, orderSearch, statusFilter, roleFilter, userIdFilter]);

  const fetchTransactions = useCallback(async () => {
    if (!paramsReady) return;
    try {
      setTxLoading(true);
      setTxError(null);
      const params = new URLSearchParams({
        page: txPage.toString(),
        page_size: pageSize.toString(),
      });
      if (txSearch.trim()) params.set("search", txSearch.trim());
      if (typeFilter) params.set("transaction_type", typeFilter);

      const res = await apiFetch(`/admin/credits/transactions?${params.toString()}`);
      if (!res.ok) throw new Error(`Failed to fetch credit ledger (${res.status}).`);
      const data = await res.json();
      setTransactions(data.items || []);
      setTxTotal(data.total || 0);
    } catch (err: any) {
      setTxError(err.message || "Failed to load credit ledger.");
    } finally {
      setTxLoading(false);
    }
  }, [paramsReady, txPage, txSearch, typeFilter]);

  useEffect(() => {
    if (activeTab === "payments") {
      fetchPaymentOrders();
    } else {
      fetchTransactions();
    }
  }, [activeTab, fetchPaymentOrders, fetchTransactions]);

  const handleDownloadPdf = async (order: PaymentOrderItem) => {
    const targetId = order.razorpay_order_id || order.id;
    try {
      setDownloadError(null);
      setDownloadingId(order.id);
      await downloadInvoicePdf(targetId, order.invoice_number || order.id.slice(0, 8));
    } catch (err: any) {
      setDownloadError(err.message || "Failed to download PDF invoice.");
    } finally {
      setDownloadingId(null);
    }
  };

  const handleOpenHtmlReceipt = (order: PaymentOrderItem) => {
    const targetId = order.razorpay_order_id || order.id;
    const url = buildPrintableInvoiceUrl(targetId, token);
    window.open(url, "_blank", "noopener,noreferrer");
  };

  const renderStatusBadge = (st: string) => {
    const s = (st || "").toLowerCase();
    if (s === "paid") {
      return (
        <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[10px] font-bold uppercase bg-emerald-50 text-emerald-700 dark:bg-emerald-950/60 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800">
          <CheckCircle2 className="w-3 h-3" />
          Paid
        </span>
      );
    }
    if (s === "failed") {
      return (
        <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[10px] font-bold uppercase bg-rose-50 text-rose-700 dark:bg-rose-950/60 dark:text-rose-300 border border-rose-200 dark:border-rose-800">
          <XCircle className="w-3 h-3" />
          Failed
        </span>
      );
    }
    return (
      <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md text-[10px] font-bold uppercase bg-amber-50 text-amber-700 dark:bg-amber-950/60 dark:text-amber-300 border border-amber-200 dark:border-amber-800">
        <Clock className="w-3 h-3" />
        {st || "Created"}
      </span>
    );
  };

  const renderTypeBadge = (type: string) => {
    switch (type) {
      case "VOUCHER_REDEMPTION":
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-purple-50 dark:bg-purple-950/50 text-purple-700 dark:text-purple-300 border border-purple-200 dark:border-purple-800">
            Voucher Code
          </span>
        );
      case "INITIAL_SIGNUP_BONUS":
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-blue-50 dark:bg-blue-950/50 text-blue-700 dark:text-blue-300 border border-blue-200 dark:border-blue-800">
            Signup Bonus
          </span>
        );
      case "ADMIN_ADJUSTMENT":
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-amber-50 dark:bg-amber-950/50 text-amber-700 dark:text-amber-300 border border-amber-200 dark:border-amber-800">
            Admin Adjust
          </span>
        );
      case "EXAM_PUBLISH_ESCROW":
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-rose-50 dark:bg-rose-950/50 text-rose-700 dark:text-rose-300 border border-rose-200 dark:border-rose-800">
            Exam Escrow
          </span>
        );
      case "RECHARGE_PURCHASE":
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-emerald-50 dark:bg-emerald-950/50 text-emerald-700 dark:text-emerald-300 border border-emerald-200 dark:border-emerald-800">
            Recharge
          </span>
        );
      default:
        return (
          <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-slate-100 dark:bg-slate-800 text-slate-600 dark:text-slate-300">
            {type}
          </span>
        );
    }
  };

  const txTotalPages = Math.max(1, Math.ceil(txTotal / pageSize));

  return (
    <div className="space-y-4">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
        <div>
          <h1 className="text-xl sm:text-2xl font-bold text-slate-900 dark:text-white tracking-tight">
            Billing &amp; Invoices
          </h1>
          <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5">
            View all user payment orders, download GST PDF invoices, and inspect the credit ledger.
          </p>
        </div>

        <button
          type="button"
          onClick={() => (activeTab === "payments" ? fetchPaymentOrders() : fetchTransactions())}
          className="inline-flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-xs font-semibold text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-800 cursor-pointer self-start sm:self-auto"
        >
          <RefreshCw className="w-3.5 h-3.5" />
          <span>Refresh</span>
        </button>
      </div>

      {/* Tabs */}
      <div className="flex items-center gap-2 border-b border-slate-200 dark:border-slate-800">
        <button
          type="button"
          onClick={() => setActiveTab("payments")}
          className={`flex items-center gap-2 px-3.5 py-2.5 text-xs font-semibold border-b-2 transition-colors cursor-pointer ${
            activeTab === "payments"
              ? "border-blue-600 text-blue-600 dark:text-blue-400"
              : "border-transparent text-slate-500 hover:text-slate-800 dark:text-slate-400 dark:hover:text-slate-200"
          }`}
        >
          <Receipt className="w-3.5 h-3.5" />
          <span>All User Bills &amp; Invoices ({ordersTotal})</span>
        </button>

        <button
          type="button"
          onClick={() => setActiveTab("ledger")}
          className={`flex items-center gap-2 px-3.5 py-2.5 text-xs font-semibold border-b-2 transition-colors cursor-pointer ${
            activeTab === "ledger"
              ? "border-blue-600 text-blue-600 dark:text-blue-400"
              : "border-transparent text-slate-500 hover:text-slate-800 dark:text-slate-400 dark:hover:text-slate-200"
          }`}
        >
          <Coins className="w-3.5 h-3.5" />
          <span>Credit Ledger</span>
        </button>
      </div>

      {/* ══════════════════════════════════════════════════════════════════ */}
      {/* TAB 1: ALL USERS PAYMENT BILLS & PDF INVOICES                    */}
      {/* ══════════════════════════════════════════════════════════════════ */}
      {activeTab === "payments" && (
        <div className="space-y-4">
          {/* Compact Summary Strip */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div className="p-3.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800">
              <div className="text-[11px] font-semibold text-slate-500 dark:text-slate-400">Paid Revenue</div>
              <div className="text-lg font-bold text-slate-900 dark:text-white mt-0.5">
                ₹{(summary.total_revenue_inr || 0).toLocaleString()}
              </div>
            </div>
            <div className="p-3.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800">
              <div className="text-[11px] font-semibold text-slate-500 dark:text-slate-400">Paid Invoices</div>
              <div className="text-lg font-bold text-slate-900 dark:text-white mt-0.5">
                {(summary.total_paid_orders || 0).toLocaleString()}
              </div>
            </div>
            <div className="p-3.5 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800">
              <div className="text-[11px] font-semibold text-slate-500 dark:text-slate-400">Avg. Order Value</div>
              <div className="text-lg font-bold text-slate-900 dark:text-white mt-0.5">
                ₹{(summary.avg_order_value_inr || 0).toLocaleString()}
              </div>
            </div>
          </div>

          {userIdFilter && (
            <div className="px-3.5 py-2.5 rounded-xl bg-blue-50 dark:bg-blue-950/40 border border-blue-200 dark:border-blue-800 flex items-center justify-between gap-2 text-xs text-blue-800 dark:text-blue-200">
              <span>
                Filtered to bills for: <strong>{userNameFilter || userIdFilter}</strong>
              </span>
              <button
                type="button"
                onClick={() => {
                  setUserIdFilter("");
                  setUserNameFilter("");
                  setOrdersPage(1);
                }}
                className="inline-flex items-center gap-1 font-semibold hover:underline cursor-pointer shrink-0"
              >
                <X className="w-3.5 h-3.5" />
                Clear User Filter
              </button>
            </div>
          )}

          {downloadError && (
            <div className="px-3.5 py-2.5 rounded-xl bg-rose-50 dark:bg-rose-950/40 border border-rose-200 dark:border-rose-800 flex items-center justify-between gap-2 text-xs text-rose-700 dark:text-rose-300">
              <span>{downloadError}</span>
              <button type="button" onClick={() => setDownloadError(null)} className="cursor-pointer">
                <X className="w-4 h-4" />
              </button>
            </div>
          )}

          {/* Filter & Search Bar */}
          <div className="p-3 sm:p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex flex-col md:flex-row gap-2.5">
            <div className="relative flex-1 min-w-0">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={orderSearch}
                onChange={(e) => {
                  setOrderSearch(e.target.value);
                  setOrdersPage(1);
                }}
                placeholder="Search user name, email, invoice #, or Razorpay order..."
                className="w-full pl-9 pr-3 py-2 text-xs rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div className="grid grid-cols-2 sm:flex items-center gap-2">
              <select
                value={roleFilter}
                onChange={(e) => {
                  setRoleFilter(e.target.value);
                  setOrdersPage(1);
                }}
                className="px-2.5 py-2 text-xs rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 focus:outline-none"
              >
                <option value="">All Roles</option>
                <option value="student">Students</option>
                <option value="teacher">Teachers</option>
                <option value="inst_admin">Inst Admins</option>
                <option value="super_admin">Admins</option>
              </select>

              <select
                value={statusFilter}
                onChange={(e) => {
                  setStatusFilter(e.target.value);
                  setOrdersPage(1);
                }}
                className="px-2.5 py-2 text-xs rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 focus:outline-none"
              >
                <option value="">All Statuses</option>
                <option value="paid">Paid</option>
                <option value="created">Pending / Created</option>
                <option value="failed">Failed</option>
              </select>
            </div>
          </div>

          {/* Bills List / Table */}
          <div className="rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
            {ordersLoading ? (
              <div className="py-16 flex flex-col items-center justify-center gap-2.5">
                <Loader2 className="w-6 h-6 text-blue-600 animate-spin" />
                <span className="text-xs text-slate-500">Loading billing invoices...</span>
              </div>
            ) : ordersError ? (
              <div className="p-6 text-center text-xs font-medium text-rose-600 dark:text-rose-400">
                {ordersError}
              </div>
            ) : orders.length === 0 ? (
              <div className="py-14 text-center text-xs text-slate-400">
                No payment bills found matching the current filters.
              </div>
            ) : (
              <>
                {/* Mobile Stacked Cards */}
                <div className="block md:hidden divide-y divide-slate-100 dark:divide-slate-800">
                  {orders.map((ord) => (
                    <div key={ord.id} className="p-3.5 space-y-2.5">
                      <div className="flex items-start justify-between gap-2">
                        <div className="min-w-0">
                          <div className="font-semibold text-sm text-slate-900 dark:text-white truncate">
                            {ord.user_name}
                          </div>
                          <div className="text-[11px] text-slate-500 dark:text-slate-400 truncate">
                            {ord.user_email} • <span className="uppercase font-medium">{ord.user_role}</span>
                          </div>
                        </div>
                        <div className="text-right shrink-0">
                          <div className="text-sm font-bold text-slate-900 dark:text-white">
                            ₹{ord.amount_inr.toLocaleString()}
                          </div>
                          <div className="mt-0.5">{renderStatusBadge(ord.status)}</div>
                        </div>
                      </div>

                      <div className="flex flex-wrap items-center justify-between gap-2 text-[11px] text-slate-600 dark:text-slate-300 bg-slate-50 dark:bg-slate-800/50 rounded-lg px-2.5 py-2">
                        <div className="min-w-0">
                          <div className="font-medium truncate">{ord.plan_name}</div>
                          <div className="font-mono text-[10px] text-slate-400 mt-0.5">
                            {ord.invoice_number || `INV-${ord.id.slice(0, 8).toUpperCase()}`}
                          </div>
                        </div>
                        <div className="text-right shrink-0">
                          {ord.credits_added > 0 && (
                            <div className="font-semibold text-blue-600 dark:text-blue-400">
                              +{ord.credits_added.toLocaleString()} cr
                            </div>
                          )}
                          <div className="text-[10px] text-slate-400">
                            {ord.created_at ? new Date(ord.created_at).toLocaleDateString() : "—"}
                          </div>
                        </div>
                      </div>

                      <div className="grid grid-cols-2 gap-2">
                        <button
                          type="button"
                          onClick={() => handleDownloadPdf(ord)}
                          disabled={downloadingId === ord.id}
                          className="inline-flex items-center justify-center gap-1.5 py-2 px-3 rounded-lg bg-blue-600 hover:bg-blue-700 disabled:opacity-60 text-white text-xs font-semibold cursor-pointer"
                        >
                          {downloadingId === ord.id ? (
                            <Loader2 className="w-3.5 h-3.5 animate-spin" />
                          ) : (
                            <Download className="w-3.5 h-3.5" />
                          )}
                          <span>Download PDF</span>
                        </button>
                        <button
                          type="button"
                          onClick={() => handleOpenHtmlReceipt(ord)}
                          className="inline-flex items-center justify-center gap-1.5 py-2 px-3 rounded-lg border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-50 dark:hover:bg-slate-800 text-xs font-semibold cursor-pointer"
                        >
                          <ExternalLink className="w-3.5 h-3.5" />
                          <span>View Invoice</span>
                        </button>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Desktop Table */}
                <div className="hidden md:block overflow-x-auto">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="bg-slate-50 dark:bg-slate-800/60 border-b border-slate-200 dark:border-slate-800 text-[11px] font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                        <th className="py-3 px-4">Invoice / Order</th>
                        <th className="py-3 px-4">User</th>
                        <th className="py-3 px-4">Plan / Description</th>
                        <th className="py-3 px-4 text-right">Amount</th>
                        <th className="py-3 px-4">Status</th>
                        <th className="py-3 px-4">Date</th>
                        <th className="py-3 px-4 text-right">PDF Bill</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                      {orders.map((ord) => (
                        <tr key={ord.id} className="hover:bg-slate-50/70 dark:hover:bg-slate-800/40">
                          <td className="py-3 px-4">
                            <div className="font-mono font-semibold text-slate-900 dark:text-white">
                              {ord.invoice_number || `INV-${ord.id.slice(0, 8).toUpperCase()}`}
                            </div>
                            <div className="text-[10px] font-mono text-slate-400 truncate max-w-[140px]">
                              {ord.razorpay_order_id || ord.id}
                            </div>
                          </td>
                          <td className="py-3 px-4">
                            <div className="font-semibold text-slate-900 dark:text-white">{ord.user_name}</div>
                            <div className="text-[11px] text-slate-500 dark:text-slate-400">
                              {ord.user_email} • <span className="uppercase">{ord.user_role}</span>
                            </div>
                          </td>
                          <td className="py-3 px-4">
                            <div className="font-medium text-slate-800 dark:text-slate-200">{ord.plan_name}</div>
                            {ord.credits_added > 0 && (
                              <div className="text-[11px] text-blue-600 dark:text-blue-400 font-medium">
                                +{ord.credits_added.toLocaleString()} credits
                              </div>
                            )}
                          </td>
                          <td className="py-3 px-4 text-right font-bold text-slate-900 dark:text-white whitespace-nowrap">
                            ₹{ord.amount_inr.toLocaleString()}
                          </td>
                          <td className="py-3 px-4">{renderStatusBadge(ord.status)}</td>
                          <td className="py-3 px-4 text-slate-500 text-[11px] whitespace-nowrap">
                            {ord.created_at ? new Date(ord.created_at).toLocaleString() : "—"}
                          </td>
                          <td className="py-3 px-4 text-right whitespace-nowrap">
                            <div className="inline-flex items-center gap-1.5">
                              <button
                                type="button"
                                onClick={() => handleDownloadPdf(ord)}
                                disabled={downloadingId === ord.id}
                                className="inline-flex items-center gap-1 px-2.5 py-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 disabled:opacity-60 text-white text-[11px] font-semibold cursor-pointer"
                                title="Download Official PDF Tax Invoice"
                              >
                                {downloadingId === ord.id ? (
                                  <Loader2 className="w-3.5 h-3.5 animate-spin" />
                                ) : (
                                  <Download className="w-3.5 h-3.5" />
                                )}
                                <span>PDF</span>
                              </button>
                              <button
                                type="button"
                                onClick={() => handleOpenHtmlReceipt(ord)}
                                className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
                                title="Open Printable Tax Invoice"
                              >
                                <ExternalLink className="w-3.5 h-3.5" />
                              </button>
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </>
            )}

            {/* Pagination */}
            <div className="p-3.5 border-t border-slate-200 dark:border-slate-800 flex items-center justify-between text-xs text-slate-500">
              <div>
                Showing {orders.length} of {ordersTotal} bills
              </div>
              <div className="flex items-center gap-1">
                <button
                  type="button"
                  disabled={ordersPage <= 1}
                  onClick={() => setOrdersPage(ordersPage - 1)}
                  className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-30 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
                >
                  <ChevronLeft className="w-4 h-4" />
                </button>
                <span className="px-2.5 py-1 font-semibold text-slate-700 dark:text-slate-300">
                  {ordersPage} / {ordersTotalPages}
                </span>
                <button
                  type="button"
                  disabled={ordersPage >= ordersTotalPages}
                  onClick={() => setOrdersPage(ordersPage + 1)}
                  className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-30 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
                >
                  <ChevronRight className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* ══════════════════════════════════════════════════════════════════ */}
      {/* TAB 2: IMMUTABLE CREDIT LEDGER                                   */}
      {/* ══════════════════════════════════════════════════════════════════ */}
      {activeTab === "ledger" && (
        <div className="space-y-4">
          {/* Filter / Search Bar */}
          <div className="p-3 sm:p-4 rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 flex flex-col md:flex-row gap-2.5">
            <div className="relative flex-1 min-w-0">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={txSearch}
                onChange={(e) => {
                  setTxSearch(e.target.value);
                  setTxPage(1);
                }}
                placeholder="Search by user email, full name, or note..."
                className="w-full pl-9 pr-3 py-2 text-xs rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <select
              value={typeFilter}
              onChange={(e) => {
                setTypeFilter(e.target.value);
                setTxPage(1);
              }}
              className="px-3 py-2 text-xs rounded-lg bg-slate-50 dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-300 focus:outline-none"
            >
              <option value="">All Transaction Types</option>
              <option value="VOUCHER_REDEMPTION">Voucher Redemption</option>
              <option value="INITIAL_SIGNUP_BONUS">Initial Signup Bonus</option>
              <option value="ADMIN_ADJUSTMENT">Admin Adjustment</option>
              <option value="RECHARGE_PURCHASE">Prepaid Recharge</option>
              <option value="EXAM_PUBLISH_ESCROW">Exam Reservation / Escrow</option>
            </select>
          </div>

          <div className="rounded-xl bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 overflow-hidden">
            {txLoading ? (
              <div className="py-16 flex flex-col items-center justify-center gap-2.5">
                <Loader2 className="w-6 h-6 text-blue-600 animate-spin" />
                <span className="text-xs text-slate-500">Loading ledger entries...</span>
              </div>
            ) : txError ? (
              <div className="p-6 text-center text-rose-600 dark:text-rose-400 text-xs font-medium">
                {txError}
              </div>
            ) : transactions.length === 0 ? (
              <div className="py-14 text-center text-slate-400 text-xs">
                No ledger transactions found matching the filter.
              </div>
            ) : (
              <>
                {/* Mobile Stacked Cards */}
                <div className="block md:hidden divide-y divide-slate-100 dark:divide-slate-800">
                  {transactions.map((tx) => (
                    <div key={tx.id} className="p-3.5 space-y-2">
                      <div className="flex items-start justify-between gap-2">
                        <div className="min-w-0">
                          <div className="font-semibold text-sm text-slate-900 dark:text-white truncate">
                            {tx.user_name}
                          </div>
                          <div className="text-[11px] text-slate-500 dark:text-slate-400 truncate">
                            {tx.user_email}
                          </div>
                        </div>
                        <div className="text-right font-mono text-sm font-bold shrink-0">
                          {tx.amount_credits > 0 ? (
                            <span className="text-emerald-600 dark:text-emerald-400">
                              +{tx.amount_credits.toLocaleString()}
                            </span>
                          ) : (
                            <span className="text-rose-600 dark:text-rose-400">
                              {tx.amount_credits.toLocaleString()}
                            </span>
                          )}
                          <div className="text-[10px] font-normal text-slate-400">
                            Bal: {tx.balance_after?.toLocaleString()}
                          </div>
                        </div>
                      </div>
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        {renderTypeBadge(tx.transaction_type)}
                        <span className="text-[10px] text-slate-400">
                          {tx.created_at ? new Date(tx.created_at).toLocaleString() : "—"}
                        </span>
                      </div>
                      {tx.description && (
                        <div className="text-xs text-slate-600 dark:text-slate-300">{tx.description}</div>
                      )}
                    </div>
                  ))}
                </div>

                {/* Desktop Table */}
                <div className="hidden md:block overflow-x-auto">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="bg-slate-50 dark:bg-slate-800/60 border-b border-slate-200 dark:border-slate-800 text-[11px] font-semibold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                        <th className="py-3 px-4">Transaction / Time</th>
                        <th className="py-3 px-4">User</th>
                        <th className="py-3 px-4">Type</th>
                        <th className="py-3 px-4 text-right">Amount</th>
                        <th className="py-3 px-4 text-right">Post-Balance</th>
                        <th className="py-3 px-4">Description</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                      {transactions.map((tx) => (
                        <tr key={tx.id} className="hover:bg-slate-50/70 dark:hover:bg-slate-800/40">
                          <td className="py-3 px-4">
                            <div className="font-mono text-[11px] font-semibold text-slate-900 dark:text-white">
                              #{tx.id.slice(0, 8)}
                            </div>
                            <div className="text-[10px] text-slate-400 mt-0.5">
                              {tx.created_at ? new Date(tx.created_at).toLocaleString() : "—"}
                            </div>
                          </td>
                          <td className="py-3 px-4">
                            <div className="font-medium text-slate-800 dark:text-slate-200">{tx.user_name}</div>
                            <div className="text-[11px] text-slate-400">{tx.user_email}</div>
                          </td>
                          <td className="py-3 px-4">{renderTypeBadge(tx.transaction_type)}</td>
                          <td className="py-3 px-4 text-right font-mono font-bold">
                            {tx.amount_credits > 0 ? (
                              <span className="text-emerald-600 dark:text-emerald-400 inline-flex items-center gap-0.5">
                                <ArrowUpRight className="w-3.5 h-3.5" />+{tx.amount_credits.toLocaleString()}
                              </span>
                            ) : (
                              <span className="text-rose-600 dark:text-rose-400 inline-flex items-center gap-0.5">
                                <ArrowDownRight className="w-3.5 h-3.5" />
                                {tx.amount_credits.toLocaleString()}
                              </span>
                            )}
                          </td>
                          <td className="py-3 px-4 text-right font-mono font-semibold text-slate-800 dark:text-slate-200">
                            {tx.balance_after?.toLocaleString()}
                          </td>
                          <td className="py-3 px-4">
                            <div className="text-slate-600 dark:text-slate-300 max-w-sm truncate" title={tx.description}>
                              {tx.description}
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </>
            )}

            <div className="p-3.5 border-t border-slate-200 dark:border-slate-800 flex items-center justify-between text-xs text-slate-500">
              <div>
                Showing {transactions.length} of {txTotal} entries
              </div>
              <div className="flex items-center gap-1">
                <button
                  type="button"
                  disabled={txPage <= 1}
                  onClick={() => setTxPage(txPage - 1)}
                  className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-30 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
                >
                  <ChevronLeft className="w-4 h-4" />
                </button>
                <span className="px-2.5 py-1 font-semibold text-slate-700 dark:text-slate-300">
                  {txPage} / {txTotalPages}
                </span>
                <button
                  type="button"
                  disabled={txPage >= txTotalPages}
                  onClick={() => setTxPage(txPage + 1)}
                  className="p-1.5 rounded-lg border border-slate-200 dark:border-slate-700 disabled:opacity-30 hover:bg-slate-100 dark:hover:bg-slate-800 cursor-pointer"
                >
                  <ChevronRight className="w-4 h-4" />
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
