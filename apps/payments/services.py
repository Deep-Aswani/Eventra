from decimal import Decimal

import stripe
from django.conf import settings
from django.db import transaction
from django.utils import timezone

from apps.ticketing.models import Booking, InventoryReservation, Ticket
from .models import Payment, PaymentWebhookEvent


class PaymentUnavailable(Exception):
    pass


def create_checkout_session(*, booking, attendee, base_url):
    with transaction.atomic():
        locked = Booking.objects.select_for_update().select_related("event", "ticket_category").get(pk=booking.pk, attendee=attendee)
        if locked.status != Booking.Status.PENDING_PAYMENT or locked.hold_expires_at is None or locked.hold_expires_at <= timezone.now():
            raise PaymentUnavailable("This booking is no longer available for payment.")
        if locked.total_amount > Decimal("9999999.99"):
            raise PaymentUnavailable("The booking total exceeds Stripe's INR payment limit.")
        reservation = InventoryReservation.objects.select_for_update().filter(booking=locked, released_at__isnull=True, expires_at__gt=timezone.now()).first()
        if not reservation:
            raise PaymentUnavailable("The ticket reservation has expired.")
        payment = locked.payments.filter(status__in=[Payment.Status.PENDING, Payment.Status.PROCESSING]).order_by("-created_at").first()
        if payment and payment.stripe_checkout_session_id:
            session = stripe.checkout.Session.retrieve(payment.stripe_checkout_session_id)
            if session.status == "open":
                return session.url
            if session.status == "complete":
                if session.payment_status == "paid":
                    return f"{base_url}/my-bookings/{locked.booking_reference}/"
                payment.status = Payment.Status.PROCESSING
                payment.save(update_fields=["status", "updated_at"])
                raise PaymentUnavailable("Stripe is still processing this payment. Refresh your booking shortly.")
            if session.payment_status == "paid":
                return_url = f"{base_url}/my-bookings/{locked.booking_reference}/"
                return return_url
            payment.status = Payment.Status.FAILED
            payment.failure_reason = "Checkout session is no longer open."
            payment.save(update_fields=["status", "failure_reason", "updated_at"])
            payment = None
        if payment:
            raise PaymentUnavailable("Payment setup is already in progress. Please refresh shortly.")
        payment = Payment.objects.create(booking=locked, amount=locked.total_amount, currency="INR", status=Payment.Status.PROCESSING)

    try:
        session = stripe.checkout.Session.create(
            mode="payment",
            line_items=[{"quantity": locked.quantity, "price_data": {
                "currency": "inr", "unit_amount": int((locked.unit_price * 100).quantize(Decimal("1"))),
                "product_data": {"name": f"{locked.event.title} — {locked.ticket_category.name}"},
            }}],
            success_url=f"{base_url}/payments/success/{locked.booking_reference}/?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{base_url}/payments/cancel/{locked.booking_reference}/",
            client_reference_id=str(locked.booking_reference),
            metadata={"booking_reference": str(locked.booking_reference), "payment_id": str(payment.pk)},
            payment_intent_data={"metadata": {"booking_reference": str(locked.booking_reference), "payment_id": str(payment.pk)}},
            expires_at=int(locked.hold_expires_at.timestamp()),
            idempotency_key=f"eventra-checkout-payment-{payment.pk}",
        )
    except stripe.StripeError as error:
        Payment.objects.filter(pk=payment.pk).update(status=Payment.Status.FAILED, failure_reason=str(error)[:2000], updated_at=timezone.now())
        raise PaymentUnavailable("Stripe could not start checkout. Please try again while your reservation is active.") from error
    Payment.objects.filter(pk=payment.pk).update(stripe_checkout_session_id=session.id, status=Payment.Status.PENDING, updated_at=timezone.now())
    return session.url


def _issue_tickets(booking):
    existing = booking.tickets.count()
    if existing < booking.quantity:
        Ticket.objects.bulk_create([Ticket(booking=booking) for _ in range(booking.quantity - existing)])


def _process_session(event_type, session):
    metadata = session.get("metadata") or {}
    payment_id = metadata.get("payment_id")
    reference = metadata.get("booking_reference") or session.get("client_reference_id")
    payment_ref = Payment.objects.filter(pk=payment_id, stripe_checkout_session_id=session.get("id")).values("pk", "booking_id").first()
    if not payment_ref:
        raise PaymentUnavailable("Stripe session does not match a payment record.")
    category_id = Booking.objects.filter(pk=payment_ref["booking_id"]).values_list("ticket_category_id", flat=True).get()
    from apps.ticketing.models import TicketCategory
    TicketCategory.objects.select_for_update().get(pk=category_id)
    booking = Booking.objects.select_for_update().get(pk=payment_ref["booking_id"])
    reservation = InventoryReservation.objects.select_for_update().filter(booking=booking).first()
    payment = Payment.objects.select_for_update().get(pk=payment_ref["pk"])
    if (reference != str(booking.booking_reference) or int(session.get("amount_total") or -1) != int(payment.amount * 100)
            or (session.get("currency") or "").lower() != payment.currency.lower()):
        raise PaymentUnavailable("Stripe session amount or booking does not match.")
    intent = session.get("payment_intent")
    intent_id = intent if isinstance(intent, str) else (intent or {}).get("id")
    if intent_id and not payment.stripe_payment_intent_id:
        payment.stripe_payment_intent_id = intent_id
    now = timezone.now()
    if event_type in {"checkout.session.completed", "checkout.session.async_payment_succeeded"}:
        if session.get("payment_status") != "paid":
            payment.status = Payment.Status.PROCESSING
        else:
            payment.status = Payment.Status.SUCCEEDED
            payment.paid_at = now
            if booking.status == Booking.Status.PENDING_PAYMENT and reservation and reservation.released_at is None and reservation.expires_at > now:
                booking.status = Booking.Status.CONFIRMED
                booking.confirmed_at = now
                booking.save(update_fields=["status", "confirmed_at", "updated_at"])
                reservation.released_at = now
                reservation.save(update_fields=["released_at"])
                _issue_tickets(booking)
            elif booking.status != Booking.Status.CONFIRMED:
                payment.failure_reason = "Payment succeeded after the inventory reservation expired; manual reconciliation required."
    elif event_type in {"checkout.session.async_payment_failed", "checkout.session.expired"}:
        if payment.status != Payment.Status.SUCCEEDED:
            payment.status = Payment.Status.FAILED
            payment.failure_reason = "Payment failed." if "failed" in event_type else "Checkout session expired or was cancelled."
    payment.save()


def _process_failed_intent(intent):
    metadata = intent.get("metadata") or {}
    payment_id = metadata.get("payment_id")
    payment_ref = Payment.objects.filter(pk=payment_id).values("pk", "booking_id").first()
    if not payment_ref:
        return
    booking = Booking.objects.select_for_update().get(pk=payment_ref["booking_id"])
    payment = Payment.objects.select_for_update().get(pk=payment_ref["pk"])
    if payment.status != Payment.Status.SUCCEEDED:
        payment.status = Payment.Status.FAILED
        error = intent.get("last_payment_error") or {}
        payment.failure_reason = str(error.get("message") or "Payment was declined.")[:2000]
        payment.save(update_fields=["status", "failure_reason", "updated_at"])


def process_webhook_event(event):
    now = timezone.now()
    webhook, created = PaymentWebhookEvent.objects.get_or_create(
        stripe_event_id=event["id"], defaults={"event_type": event["type"]})
    if not created and webhook.processing_status == PaymentWebhookEvent.ProcessingStatus.PROCESSED:
        return
    try:
        with transaction.atomic():
            webhook = PaymentWebhookEvent.objects.select_for_update().get(pk=webhook.pk)
            if webhook.processing_status == PaymentWebhookEvent.ProcessingStatus.PROCESSED:
                return
            event_type = event["type"]
            if event_type in {"checkout.session.completed", "checkout.session.async_payment_succeeded", "checkout.session.async_payment_failed", "checkout.session.expired"}:
                _process_session(event_type, event["data"]["object"])
            elif event_type == "payment_intent.payment_failed":
                _process_failed_intent(event["data"]["object"])
            webhook.processing_status = PaymentWebhookEvent.ProcessingStatus.PROCESSED
            webhook.processed_at = now
            webhook.save(update_fields=["processing_status", "processed_at"])
    except Exception:
        PaymentWebhookEvent.objects.filter(pk=webhook.pk).update(processing_status=PaymentWebhookEvent.ProcessingStatus.FAILED)
        raise
