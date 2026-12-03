import { apiFetch, getApiV1 } from "./api";

/**
 * Downloads an official Tax Invoice PDF for the specified payment order ID.
 * Uses scoped apiFetch authorization (supports admin_token in /admin and user token elsewhere).
 */
export async function downloadInvoicePdf(orderId: string, invoiceNumber?: string | null): Promise<void> {
  const res = await apiFetch(`/payments/receipt/${encodeURIComponent(orderId)}/pdf`, {
    method: "GET",
  });

  if (!res.ok) {
    let detail = `Failed to download PDF invoice (Status ${res.status})`;
    try {
      const errData = await res.json();
      if (errData?.detail) detail = errData.detail;
    } catch {
      // ignore non-JSON error body
    }
    throw new Error(detail);
  }

  const blob = await res.blob();
  const safeName = (invoiceNumber || orderId).replace(/[^\w.-]+/g, "_");
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `Tax-Invoice-${safeName}.pdf`;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/**
 * Builds the API URL for viewing or printing the HTML invoice in a new tab.
 */
export function buildPrintableInvoiceUrl(orderId: string, token?: string | null): string {
  const base = `${getApiV1()}/payments/receipt/${encodeURIComponent(orderId)}/html`;
  if (token) {
    return `${base}?token=${encodeURIComponent(token)}`;
  }
  return base;
}
