
from app.models.credit_request import CreditRequest
from app.models.notification import Notification
from app.models.exam import AuditLog
from app.models.payment import PaymentOrder
from app.utils.timezone import now_utc
from pydantic import BaseModel, Field, EmailStr
from jose import jwt
import uuid
from io import BytesIO
from urllib.parse import quote
from fastapi import APIRouter, Depends, HTTPException, Request, Header, Response, status
from fastapi.responses import HTMLResponse
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen import canvas
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models.user import User
from app.models.exam import Exam
from app.models.workspace import WorkspaceMember
from app.utils.security import get_current_user, RoleChecker
from app.services.payment_service import payment_service
from app.schemas.payment import (
    SubscriptionPlan,
    CreateOrderRequest,
    CreateOrderResponse,
    VerifyPaymentRequest,
    VerifyPaymentResponse,
    ExamBillPreviewResponse,
    CreateExamOrderRequest,
    CreateExamOrderResponse,
    VerifyExamPaymentRequest,
    VerifyExamPaymentResponse,
    PaymentReceiptResponse,
    PaymentHistoryItem,
    CreditRechargePackage,
    CreditWalletBalanceResponse,
    CreateRechargeOrderRequest,
    CreateRechargeOrderResponse,
    VerifyRechargePaymentRequest,
    VerifyRechargePaymentResponse,
    PayExamWithCreditsResponse,
    CreditTransactionResponse
)
from app.schemas.coupon import RedeemCouponRequest, RedeemCouponResponse
from app.services.coupon_service import coupon_service
from app.utils.rate_limiter import rate_limit_dependency

router = APIRouter(prefix="/payments", tags=["payments"])
teacher_required = RoleChecker(["teacher", "inst_admin", "super_admin"])

# =============================================================================
# Helper: Verify Teacher Exam Access
# =============================================================================
def get_authorized_exam(exam_id: str, user: User, db: Session) -> Exam:
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.is_deleted == False).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Assessment not found")
        
    if user.role != "super_admin":
        if exam.created_by != user.id:
            if exam.workspace_id:
                is_member = db.query(WorkspaceMember).filter(
                    WorkspaceMember.workspace_id == exam.workspace_id,
                    WorkspaceMember.user_id == user.id
                ).first()
                if not is_member:
                    raise HTTPException(status_code=403, detail="Access denied: You are not authorized to manage payments for this assessment")
            else:
                raise HTTPException(status_code=403, detail="Access denied to this assessment")
    return exam


def get_opt_user(request: Request, db: Session) -> Optional[User]:
    token = None
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ", 1)[1]
    elif "token" in request.query_params:
        token = request.query_params.get("token")
    elif request.cookies.get("admin_token"):
        token = request.cookies.get("admin_token")
    elif request.cookies.get("token"):
        token = request.cookies.get("token")
    elif request.cookies.get("auth_token"):
        token = request.cookies.get("auth_token")
        
    if not token:
        return None
    try:
        from app.config import settings
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": True})
        user_id = payload.get("sub")
        if user_id:
            return db.query(User).filter(User.id == user_id, User.is_deleted == False).first()
    except Exception:
        return None
    return None


# =============================================================================
# Per-Test Exam Billing & Razorpay Checkout Endpoints
# =============================================================================
@router.get("/exam/{exam_id}/preview", response_model=ExamBillPreviewResponse)
def get_exam_payment_preview(
    exam_id: str,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Returns trusted server-side price preview for an individual exam:
    billable_units = student_count * question_count.
    Includes subtotal, GST breakdown, current payment status, can_publish flag,
    and user prepaid credit balance info.
    """
    exam = get_authorized_exam(exam_id, current_user, db)
    return payment_service.get_exam_preview(exam, db, current_user)


@router.post("/exam/{exam_id}/create-order", response_model=CreateExamOrderResponse)
def create_exam_payment_order(
    exam_id: str,
    req: Optional[CreateExamOrderRequest] = None,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Creates a server-side Razorpay payment order for this specific test.
    The final amount is calculated exclusively on the backend from enrolled student count and question count.
    """
    exam = get_authorized_exam(exam_id, current_user, db)
    notes = req.notes if req else None
    return payment_service.create_exam_payment_order(
        exam=exam,
        user=current_user,
        notes=notes,
        db=db
    )


@router.post("/exam/create-order", response_model=CreateExamOrderResponse)
def create_exam_payment_order_body(
    req: CreateExamOrderRequest,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Creates a server-side Razorpay payment order for an exam when exam_id is supplied in the request body.
    """
    target_exam_id = req.exam_id
    if not target_exam_id:
        raise HTTPException(status_code=400, detail="exam_id is required in request body")
    exam = get_authorized_exam(target_exam_id, current_user, db)
    return payment_service.create_exam_payment_order(
        exam=exam,
        user=current_user,
        notes=req.notes,
        db=db
    )


@router.post("/exam/verify-payment", response_model=VerifyExamPaymentResponse)
def verify_exam_payment(
    req: VerifyExamPaymentRequest,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Validates Razorpay payment signature (HMAC-SHA256) and unlocks the examination.
    Guaranteed idempotent: duplicate submissions or retries return success without re-charging.
    """
    return payment_service.verify_exam_payment(
        user=current_user,
        razorpay_order_id=req.razorpay_order_id,
        razorpay_payment_id=req.razorpay_payment_id,
        razorpay_signature=req.razorpay_signature,
        db=db
    )


# =============================================================================
# Prepaid Credits & Wallet Management Endpoints
# =============================================================================
@router.get("/credits/balance", response_model=CreditWalletBalanceResponse)
def get_credit_wallet_balance(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns the current credit balance of the authenticated user,
    pricing rate per unit, and available recharge packages.
    """
    return payment_service.get_credits_balance(user=current_user, db=db)


@router.get("/credits/packages", response_model=List[CreditRechargePackage])
def get_credit_recharge_packages(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns the list of configurable prepaid credit recharge packages.
    Accessible to all authenticated users (teachers, students, and admins).
    """
    return payment_service.get_recharge_packages(db=db)


@router.post("/credits/recharge-order", response_model=CreateRechargeOrderResponse)
def create_credit_recharge_order(
    req: CreateRechargeOrderRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Creates a server-side Razorpay order to recharge prepaid credits.
    Accessible to all authenticated users (teachers, students, and admins).
    """
    return payment_service.create_recharge_order(
        user=current_user,
        package_id=req.package_id,
        db=db
    )


@router.post("/credits/verify-recharge", response_model=VerifyRechargePaymentResponse)
def verify_credit_recharge_payment(
    req: VerifyRechargePaymentRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Verifies payment signature for a credit recharge order and credits user's wallet.
    Idempotent and atomic. Accessible to all authenticated users.
    """
    return payment_service.verify_recharge_payment(
        user=current_user,
        razorpay_order_id=req.razorpay_order_id,
        razorpay_payment_id=req.razorpay_payment_id,
        razorpay_signature=req.razorpay_signature,
        db=db
    )


@router.post("/exam/{exam_id}/pay-with-credits", response_model=PayExamWithCreditsResponse)
def pay_exam_with_prepaid_credits(
    exam_id: str,
    current_user: User = Depends(teacher_required),
    db: Session = Depends(get_db)
):
    """
    Unlocks an assessment by atomically deducting the required credits from the teacher's wallet.
    Alternative to direct per-test Razorpay payment.
    """
    exam = get_authorized_exam(exam_id, current_user, db)
    return payment_service.pay_exam_with_credits(
        exam=exam,
        user=current_user,
        db=db
    )


@router.get("/credits/transactions", response_model=List[CreditTransactionResponse])
def get_credit_transaction_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Returns the chronological credit ledger transactions for the user (recharges, exam deductions, refunds, grants).
    """
    return payment_service.get_credit_transactions(user=current_user, db=db)


@router.post("/credits/redeem-coupon", response_model=RedeemCouponResponse, dependencies=[Depends(rate_limit_dependency(max_requests=10, window_seconds=600))])
def redeem_credit_coupon(
    req: RedeemCouponRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Redeems a unique voucher code, crediting the user's wallet atomically and logging an immutable CreditTransaction.
    Protected with rate limiting against brute-force code enumeration.
    """
    return coupon_service.redeem_coupon(code=req.code, user=current_user, db=db)


@router.post("/webhook")
async def razorpay_webhook(
    request: Request,
    x_razorpay_signature: Optional[str] = Header(None, alias="X-Razorpay-Signature"),
    db: Session = Depends(get_db)
):
    """
    Webhook handler for asynchronous Razorpay events (order.paid, payment.captured, payment.failed).
    Validates HMAC-SHA256 signature against the raw request body.
    Handles duplicate events safely and idempotently.
    """
    raw_body = await request.body()
    result = payment_service.handle_webhook(
        raw_body=raw_body,
        signature_header=x_razorpay_signature,
        db=db
    )
    return result


@router.get("/receipt/{order_id}", response_model=PaymentReceiptResponse)
def get_payment_receipt(
    order_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Fetches structured payment receipt details for an authorized instructor.
    """
    return payment_service.get_receipt(order_id, current_user, db)


def _resolve_receipt_context(
    order_id: str,
    request: Request,
    token: Optional[str],
    db: Session,
):
    """Shared authorization, receipt resolution, and line-item formatting for HTML and PDF invoices."""
    user = get_opt_user(request, db)
    if not user and token:
        try:
            from app.config import settings
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"], options={"verify_exp": True})
            user_id = payload.get("sub")
            if user_id:
                user = db.query(User).filter(User.id == user_id, User.is_deleted == False).first()
        except Exception:
            pass

    order = db.query(PaymentOrder).filter(
        (PaymentOrder.id == order_id) |
        (PaymentOrder.razorpay_order_id == order_id) |
        (PaymentOrder.exam_id == order_id)
    ).order_by(PaymentOrder.created_at.desc()).first()

    if not order:
        raise HTTPException(status_code=404, detail="Payment receipt not found.")

    if user:
        is_admin_user = user.role in ["super_admin", "admin", "inst_admin"]
        if not is_admin_user and order.user_id != user.id and order.status != "paid":
            raise HTTPException(status_code=403, detail="Access denied: You do not have permission to view this receipt.")
    else:
        if order.status != "paid":
            raise HTTPException(status_code=401, detail="Authentication required to view tax invoice.")

    receipt = payment_service.get_receipt(order_id, user, db)

    subtotal_inr = (receipt.subtotal_paise or 0) / 100.0
    tax_inr = (receipt.tax_paise or 0) / 100.0
    total_inr = (receipt.amount_paise or 0) / 100.0
    rate_inr = (receipt.rate_per_unit_paise or 0) / 100.0
    total_display = receipt.formatted_total or f"₹{total_inr:.2f}"

    order_type = getattr(receipt, "order_type", None) or "EXAM_PAYMENT"
    credits_added = getattr(receipt, "credits_added", 0) or 0
    plan_name = getattr(receipt, "plan_name", None) or (receipt.exam_name if receipt.exam_name else None)

    if order_type == "CREDIT_RECHARGE" or credits_added > 0:
        item_title = plan_name or f"Wallet Credit Package ({credits_added:,} Credits)"
        item_desc = f"{credits_added:,} Platform Wallet Credits allocated to account"
        col_qty = f"{credits_added:,} Credits"
        col_units = "Credit Package"
        col_rate = f"₹{subtotal_inr:.2f}"
        pdf_rate = f"Rs. {subtotal_inr:,.2f}"
    elif order_type == "SUBSCRIPTION":
        item_title = plan_name or "Testora Cloud Subscription Plan"
        item_desc = "Academic Assessment Infrastructure & AI Analytics Access"
        col_qty = "1 Subscription"
        col_units = "Cloud Plan"
        col_rate = f"₹{subtotal_inr:.2f}"
        pdf_rate = f"Rs. {subtotal_inr:,.2f}"
    else:
        item_title = receipt.exam_name or "Online Examination Publishing"
        item_desc = f"Exam Code: {receipt.exam_code or 'N/A'}"
        col_qty = f"{receipt.student_count or 0} Candidates x {receipt.question_count or 0} Qs"
        col_units = f"{receipt.billable_units or 0} Units"
        col_rate = f"₹{rate_inr:.2f}"
        pdf_rate = f"Rs. {rate_inr:,.2f}"

    safe_invoice = (receipt.invoice_number or order_id).replace("/", "-").replace(" ", "_")

    return {
        "order": order,
        "receipt": receipt,
        "subtotal_inr": subtotal_inr,
        "tax_inr": tax_inr,
        "total_inr": total_inr,
        "total_display": total_display,
        "order_type": order_type,
        "item_title": item_title,
        "item_desc": item_desc,
        "col_qty": col_qty,
        "col_units": col_units,
        "col_rate": col_rate,
        "pdf_rate": pdf_rate,
        "safe_invoice": safe_invoice,
    }


def _render_receipt_pdf_bytes(ctx: dict) -> bytes:
    """Renders an official A4 Tax Invoice PDF using ReportLab with ASCII-safe currency formatting."""
    receipt = ctx["receipt"]
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    margin = 44
    content_w = width - (2 * margin)

    # Top Navy Banner
    c.setFillColor(colors.HexColor("#0f172a"))
    c.rect(0, height - 108, width, 108, fill=1, stroke=0)

    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(margin, height - 48, "TESTORA QUIZ")
    c.setFont("Helvetica", 9.5)
    c.setFillColor(colors.HexColor("#cbd5e1"))
    c.drawString(margin, height - 66, "AI-Powered Examination & Assessment Platform | billing@testoraquiz.com")
    c.drawString(margin, height - 80, "GSTIN: 27AAACT1234A1Z5   |   SAC / HSN: 998431 (Online Educational Testing)")

    # Right side of banner: TAX INVOICE + Status badge
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 15)
    c.drawRightString(width - margin, height - 44, "TAX INVOICE")
    c.setFont("Helvetica", 9.5)
    c.setFillColor(colors.HexColor("#93c5fd"))
    c.drawRightString(width - margin, height - 62, f"Invoice #: {receipt.invoice_number}")
    status_label = str(receipt.status or "paid").upper()
    c.setFillColor(colors.HexColor("#4ade80") if status_label == "PAID" else colors.HexColor("#fbbf24"))
    c.setFont("Helvetica-Bold", 10)
    c.drawRightString(width - margin, height - 78, f"STATUS: {status_label}")

    y = height - 140

    # Two-column Billing & Order Meta Box
    box_h = 98
    c.setFillColor(colors.HexColor("#f8fafc"))
    c.setStrokeColor(colors.HexColor("#e2e8f0"))
    c.roundRect(margin, y - box_h, content_w, box_h, 6, fill=1, stroke=1)

    col_mid = margin + (content_w * 0.52)
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(margin + 14, y - 18, "BILLED TO")
    c.drawString(col_mid, y - 18, "PAYMENT & ORDER DETAILS")

    c.setFillColor(colors.HexColor("#0f172a"))
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(margin + 14, y - 35, str(receipt.user_name or "Valued Member")[:42])
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(margin + 14, y - 50, str(receipt.user_email or "-")[:48])
    c.drawString(margin + 14, y - 65, f"Account / Inst: {str(receipt.institution_name or 'Testora User')[:38]}")
    created_str = receipt.created_at.strftime("%d %b %Y, %I:%M %p UTC") if receipt.created_at else "-"
    c.drawString(margin + 14, y - 80, f"Issued: {created_str}")

    c.setFont("Helvetica", 8.8)
    c.drawString(col_mid, y - 35, f"Order ID: {str(receipt.order_id or '-')[:34]}")
    c.drawString(col_mid, y - 50, f"Payment ID: {str(receipt.payment_id or 'Pending / Wallet')[:34]}")
    c.drawString(col_mid, y - 65, f"Order Type: {str(ctx['order_type']).replace('_', ' ')}")
    c.drawString(col_mid, y - 80, f"Currency: {receipt.currency or 'INR'}")

    y -= (box_h + 26)

    # Line Item Table Header
    header_h = 26
    c.setFillColor(colors.HexColor("#1e293b"))
    c.rect(margin, y - header_h, content_w, header_h, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(margin + 10, y - 17, "DESCRIPTION")
    c.drawString(margin + 235, y - 17, "UNITS / CREDITS")
    c.drawRightString(width - margin - 92, y - 17, "RATE")
    c.drawRightString(width - margin - 10, y - 17, "AMOUNT")

    y -= header_h

    # Line Item Row
    title_lines = simpleSplit(str(ctx["item_title"]), "Helvetica-Bold", 10, 210)
    desc_lines = simpleSplit(str(ctx["item_desc"]), "Helvetica", 8.5, 210)
    row_lines = max(len(title_lines) + len(desc_lines), 2)
    row_h = max(48, row_lines * 13 + 18)

    c.setFillColor(colors.white)
    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.rect(margin, y - row_h, content_w, row_h, fill=1, stroke=1)

    text_y = y - 18
    c.setFillColor(colors.HexColor("#0f172a"))
    c.setFont("Helvetica-Bold", 9.8)
    for line in title_lines:
        c.drawString(margin + 10, text_y, line)
        text_y -= 13
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica", 8.5)
    for line in desc_lines:
        c.drawString(margin + 10, text_y, line)
        text_y -= 12

    c.setFillColor(colors.HexColor("#1e293b"))
    c.setFont("Helvetica", 9)
    c.drawString(margin + 235, y - 20, str(ctx["col_qty"])[:24])
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica", 8)
    c.drawString(margin + 235, y - 34, str(ctx["col_units"])[:24])

    c.setFillColor(colors.HexColor("#1e293b"))
    c.setFont("Helvetica", 9)
    c.drawRightString(width - margin - 92, y - 22, ctx["pdf_rate"])
    c.setFont("Helvetica-Bold", 9.5)
    c.drawRightString(width - margin - 10, y - 22, f"Rs. {ctx['subtotal_inr']:,.2f}")

    y -= (row_h + 24)

    # Totals Summary Box on Right
    tot_w = 240
    tot_x = width - margin - tot_w
    tot_h = 84
    c.setFillColor(colors.HexColor("#f8fafc"))
    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.roundRect(tot_x, y - tot_h, tot_w, tot_h, 6, fill=1, stroke=1)

    c.setFont("Helvetica", 9.2)
    c.setFillColor(colors.HexColor("#475569"))
    c.drawString(tot_x + 14, y - 22, "Subtotal:")
    c.drawRightString(tot_x + tot_w - 14, y - 22, f"Rs. {ctx['subtotal_inr']:,.2f}")

    c.drawString(tot_x + 14, y - 40, f"GST ({receipt.tax_percentage}%):")
    c.drawRightString(tot_x + tot_w - 14, y - 40, f"Rs. {ctx['tax_inr']:,.2f}")

    c.setStrokeColor(colors.HexColor("#cbd5e1"))
    c.line(tot_x + 14, y - 50, tot_x + tot_w - 14, y - 50)

    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(colors.HexColor("#0f172a"))
    c.drawString(tot_x + 14, y - 70, "Total Amount:")
    c.setFillColor(colors.HexColor("#047857"))
    c.drawRightString(tot_x + tot_w - 14, y - 70, f"Rs. {ctx['total_inr']:,.2f}")

    # Footer
    c.setStrokeColor(colors.HexColor("#e2e8f0"))
    c.line(margin, 72, width - margin, 72)
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont("Helvetica", 8.5)
    c.drawString(margin, 54, "This is a computer-generated GST tax invoice issued by Testora Quiz. No physical signature required.")
    c.drawString(margin, 40, "Support: billing@testoraquiz.com  |  https://testoraquiz.com")

    c.showPage()
    c.save()
    return buffer.getvalue()


@router.get("/receipt/{order_id}/pdf")
def get_payment_receipt_pdf(
    order_id: str,
    request: Request,
    token: Optional[str] = None,
    db: Session = Depends(get_db),
):
    """
    Generates and downloads an official A4 PDF Tax Invoice & Payment Receipt for any authorized user or admin.
    """
    ctx = _resolve_receipt_context(order_id, request, token, db)
    pdf_bytes = _render_receipt_pdf_bytes(ctx)
    headers = {
        "Content-Disposition": f'attachment; filename="Tax-Invoice-{ctx["safe_invoice"]}.pdf"',
        "Cache-Control": "no-store",
    }
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)


@router.get("/receipt/{order_id}/html", response_class=HTMLResponse)
def get_payment_receipt_html(
    order_id: str,
    request: Request,
    token: Optional[str] = None,
    download: bool = False,
    db: Session = Depends(get_db)
):
    """
    Renders an official, printable Tax Invoice & Payment Receipt HTML document.
    Supports authorization via Bearer header, cookies, or '?token=' query parameter for opening in new tab.
    Verified paid orders can also be viewed via direct order ID capability link.
    """
    ctx = _resolve_receipt_context(order_id, request, token, db)
    receipt = ctx["receipt"]
    subtotal_inr = ctx["subtotal_inr"]
    tax_inr = ctx["tax_inr"]
    total_display = ctx["total_display"]
    item_title = ctx["item_title"]
    item_desc = ctx["item_desc"]
    col_qty = ctx["col_qty"]
    col_units = ctx["col_units"]
    col_rate = ctx["col_rate"]
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tax Invoice - {receipt.invoice_number}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            color: #1f2937;
            background: #f9fafb;
            margin: 0;
            padding: 40px 20px;
        }}
        .receipt-card {{
            max-width: 680px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 12px;
            padding: 40px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.06);
            border: 1px solid #e5e7eb;
        }}
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #f3f4f6;
            padding-bottom: 24px;
            margin-bottom: 24px;
        }}
        .brand {{
            font-size: 22px;
            font-weight: 800;
            color: #c84b18;
            letter-spacing: -0.5px;
        }}
        .invoice-title {{
            text-align: right;
        }}
        .invoice-title h2 {{
            margin: 0;
            font-size: 18px;
            color: #111827;
        }}
        .invoice-title p {{
            margin: 4px 0 0;
            font-size: 12px;
            color: #6b7280;
        }}
        .grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 24px;
            font-size: 13px;
        }}
        .grid dt {{
            color: #6b7280;
            font-weight: 500;
        }}
        .grid dd {{
            margin: 2px 0 0;
            font-weight: 600;
            color: #111827;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 24px 0;
            font-size: 13px;
        }}
        th {{
            background: #f9fafb;
            text-align: left;
            padding: 10px 12px;
            border-bottom: 1px solid #e5e7eb;
            color: #4b5563;
        }}
        td {{
            padding: 12px;
            border-bottom: 1px solid #f3f4f6;
        }}
        .totals {{
            margin-left: auto;
            width: 260px;
            margin-top: 16px;
        }}
        .totals-row {{
            display: flex;
            justify-content: space-between;
            padding: 6px 0;
            font-size: 13px;
            color: #4b5563;
        }}
        .totals-row.grand {{
            font-size: 16px;
            font-weight: 800;
            color: #111827;
            border-top: 2px solid #e5e7eb;
            padding-top: 12px;
            margin-top: 6px;
        }}
        .badge {{
            display: inline-block;
            background: #ecfdf5;
            color: #059669;
            font-weight: 700;
            font-size: 11px;
            padding: 4px 10px;
            border-radius: 9999px;
            border: 1px solid #a7f3d0;
        }}
        .footer {{
            text-align: center;
            font-size: 11px;
            color: #9ca3af;
            margin-top: 36px;
            border-top: 1px solid #f3f4f6;
            padding-top: 16px;
        }}
        @media print {{
            body {{
                background: #ffffff;
                padding: 0;
            }}
            .receipt-card {{
                box-shadow: none;
                border: none;
                padding: 0;
            }}
            .no-print {{
                display: none;
            }}
        }}
    </style>
</head>
<body>
    <div class="receipt-card">
        <div class="header">
            <div>
                <div class="brand">Testora Quiz</div>
                <div style="font-size: 12px; color: #6b7280; margin-top: 4px;">AI Examination & Assessment Cloud</div>
            </div>
            <div class="invoice-title">
                <h2>TAX INVOICE</h2>
                <p>Invoice #: <strong>{receipt.invoice_number}</strong></p>
                <p>Date: {receipt.created_at.strftime('%d %b %Y, %I:%M %p UTC') if receipt.created_at else 'N/A'}</p>
            </div>
        </div>

        <div class="grid">
            <div>
                <dt>Billed To:</dt>
                <dd>{receipt.user_name}</dd>
                <dd style="font-weight: normal; color: #4b5563;">{receipt.user_email}</dd>
                <dd style="font-weight: normal; color: #4b5563;">{receipt.institution_name}</dd>
            </div>
            <div style="text-align: right;">
                <dt>Payment Status:</dt>
                <dd><span class="badge">PAID • VERIFIED</span></dd>
                <dt style="margin-top: 10px;">Payment Gateway:</dt>
                <dd style="font-family: monospace; font-size: 11px;">Razorpay ({receipt.payment_id or 'N/A'})</dd>
                <dt style="margin-top: 4px;">Order ID:</dt>
                <dd style="font-family: monospace; font-size: 11px;">{receipt.order_id}</dd>
            </div>
        </div>

        <table>
            <thead>
                <tr>
                    <th>Item Description</th>
                    <th style="text-align: center;">Details / Allocation</th>
                    <th style="text-align: center;">Type / Units</th>
                    <th style="text-align: right;">Unit Rate</th>
                    <th style="text-align: right;">Amount (INR)</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>
                        <strong>{item_title}</strong>
                        <div style="font-size: 11px; color: #6b7280;">{item_desc}</div>
                    </td>
                    <td style="text-align: center;">{col_qty}</td>
                    <td style="text-align: center;">{col_units}</td>
                    <td style="text-align: right;">{col_rate}</td>
                    <td style="text-align: right;">₹{subtotal_inr:.2f}</td>
                </tr>
            </tbody>
        </table>

        <div class="totals">
            <div class="totals-row">
                <span>Subtotal:</span>
                <span>₹{subtotal_inr:.2f}</span>
            </div>
            <div class="totals-row">
                <span>GST ({receipt.tax_percentage}%):</span>
                <span>₹{tax_inr:.2f}</span>
            </div>
            <div class="totals-row grand">
                <span>Total Paid:</span>
                <span>{total_display}</span>
            </div>
        </div>

        <div class="footer">
            <p>This is a computer-generated tax invoice. Thank you for using Testora Quiz!</p>
            <div class="no-print" style="margin-top: 14px; display: flex; flex-wrap: wrap; gap: 10px; justify-content: center;">
                <a href="/api/v1/payments/receipt/{quote(order_id, safe='')}/pdf{('?token=' + quote(token, safe='')) if token else ''}" style="padding: 9px 18px; background: #1d4ed8; color: white; text-decoration: none; border-radius: 6px; font-weight: 600; display: inline-block;">
                    Download PDF
                </a>
                <button onclick="window.print()" style="padding: 9px 18px; background: #c84b18; color: white; border: none; border-radius: 6px; font-weight: 600; cursor: pointer;">
                    Print
                </button>
                <a href="?download=1{('&token=' + quote(token, safe='')) if token else ''}" style="padding: 9px 18px; background: #1e293b; color: white; text-decoration: none; border-radius: 6px; font-weight: 600; display: inline-block;">
                    Download HTML Copy
                </a>
            </div>
        </div>
    </div>
</body>
</html>
"""
    headers = {}
    if download:
        safe_invoice = (receipt.invoice_number or order_id).replace("/", "-").replace(" ", "_")
        headers["Content-Disposition"] = f'attachment; filename="Tax-Invoice-{safe_invoice}.html"'
    return HTMLResponse(content=html_content, headers=headers)


@router.get("/history", response_model=List[PaymentHistoryItem])
def get_payment_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Fetches full payment transaction history for the authenticated user,
    including both per-test exam payments and subscription orders.
    """
    return payment_service.get_user_history(user=current_user, db=db)


# =============================================================================
# Subscription Plans (Preserved Legacy Catalog)
# =============================================================================
@router.get("/plans", response_model=List[SubscriptionPlan])
def list_subscription_plans():
    return payment_service.get_plans()

@router.post("/create-order", response_model=CreateOrderResponse)
def create_subscription_order(
    req: CreateOrderRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return payment_service.create_subscription_order(
        user=current_user,
        plan_id=req.plan_id,
        notes=req.notes,
        db=db
    )

@router.post("/verify-payment", response_model=VerifyPaymentResponse)
def verify_subscription_payment(
    req: VerifyPaymentRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return payment_service.verify_payment(
        user=current_user,
        razorpay_order_id=req.razorpay_order_id,
        razorpay_payment_id=req.razorpay_payment_id,
        razorpay_signature=req.razorpay_signature,
        db=db
    )


# =============================================================================
# Teacher Free Credit / Institutional Requests
# =============================================================================

class CreditRequestSubmit(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr
    phone: Optional[str] = None
    institution_name: str = Field(..., min_length=2, max_length=255)
    department: Optional[str] = None
    designation: Optional[str] = None
    institution_email: Optional[str] = None
    requested_credits: int = Field(default=10000, ge=100, le=100000)
    purpose: str = Field(..., min_length=5)
    estimated_students: int = Field(default=0, ge=0)





@router.post("/credit-requests")
def submit_institutional_credit_request(
    payload: CreditRequestSubmit,
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Submits a free credit grant application (e.g. 10,000 Institutional Credits).
    - Can be submitted by logged-in faculty or prospective institutional partners.
    - Automatically links to user profile if authenticated.
    """
    current_user = get_opt_user(request, db)
    user_id = current_user.id if current_user else None

    # Check if there is an existing pending request with same email to avoid accidental duplicate flood
    existing = db.query(CreditRequest).filter(
        CreditRequest.email == payload.email.lower().strip(),
        CreditRequest.status.in_(["Pending", "Under Review"]),
        CreditRequest.is_deleted == False
    ).first()

    if existing:
        return {
            "success": True,
            "message": f"You already have an active request ({existing.request_code}) currently under review. Our administrative board will process it shortly.",
            "request_code": existing.request_code,
            "status": existing.status,
            "is_existing": True
        }

    request_code = f"CR-INST-{uuid.uuid4().hex[:6].upper()}"

    new_req = CreditRequest(
        id=str(uuid.uuid4()),
        request_code=request_code,
        user_id=user_id,
        name=payload.name.strip(),
        email=payload.email.lower().strip(),
        phone=payload.phone.strip() if payload.phone else None,
        institution_name=payload.institution_name.strip(),
        department=payload.department.strip() if payload.department else None,
        designation=payload.designation.strip() if payload.designation else None,
        institution_email=payload.institution_email.lower().strip() if payload.institution_email else None,
        requested_credits=payload.requested_credits or 10000,
        purpose=payload.purpose.strip(),
        estimated_students=payload.estimated_students or 0,
        status="Pending",
        credits_issued=False,
        created_at=now_utc()
    )
    db.add(new_req)
    db.flush()

    # Log audit
    import json
    audit = AuditLog(
        id=str(uuid.uuid4()),
        user_id=user_id,
        action="SUBMIT_CREDIT_REQUEST",
        details=json.dumps({
            "request_code": request_code,
            "institution": payload.institution_name,
            "requested_credits": payload.requested_credits,
            "email": payload.email
        }),
        timestamp=now_utc()
    )
    db.add(audit)

    # In-app notification for logged-in user
    if user_id:
        try:
            notif = Notification(
                id=str(uuid.uuid4()),
                user_id=user_id,
                title=f"Application Received: {request_code}",
                message=f"Your request for {payload.requested_credits:,} institutional credits for {payload.institution_name} has been submitted to the Admin Desk.",
                type="info",
                link="/dashboard/teacher/profile"
            )
            db.add(notif)
        except Exception:
            pass

    db.commit()
    db.refresh(new_req)

    return {
        "success": True,
        "message": f"Credit request {request_code} has been successfully submitted! Our academic review team will evaluate your application within 24 hours.",
        "request_code": request_code,
        "requested_credits": new_req.requested_credits,
        "status": new_req.status
    }


@router.get("/credit-requests/mine")
def get_my_credit_requests(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Returns the logged-in user's submitted credit requests and current review/issuance status.
    """
    current_user = get_opt_user(request, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Authentication required")

    requests = db.query(CreditRequest).filter(
        (CreditRequest.user_id == current_user.id) | (CreditRequest.email == current_user.email.lower().strip()),
        CreditRequest.is_deleted == False
    ).order_by(CreditRequest.created_at.desc()).all()

    return [
        {
            "id": r.id,
            "request_code": r.request_code,
            "institution_name": r.institution_name,
            "department": r.department,
            "designation": r.designation,
            "requested_credits": r.requested_credits,
            "approved_credits": r.approved_credits,
            "purpose": r.purpose,
            "estimated_students": r.estimated_students,
            "status": r.status,
            "credits_issued": r.credits_issued,
            "credits_issued_at": r.credits_issued_at.isoformat() if r.credits_issued_at else None,
            "decision_reason": r.decision_reason,
            "decision_date": r.decision_date.isoformat() if r.decision_date else None,
            "created_at": r.created_at.isoformat() if r.created_at else None
        }
        for r in requests
    ]
