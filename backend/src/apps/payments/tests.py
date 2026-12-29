from datetime import timedelta
from decimal import Decimal
import json
import hashlib
import hmac
import time

import stripe
from django.test import TestCase, override_settings
from django.utils import timezone
from unittest.mock import patch

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.ticketing.models import Booking, InventoryReservation, Ticket, TicketCategory
from apps.ticketing.services import create_booking

from .models import Payment, PaymentWebhookEvent
from .services import PaymentUnavailable, create_checkout_session, process_webhook_event


class StripePaymentTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="pay@example.test", email="pay@example.test", password="pass12345", role=User.Role.ATTENDEE)
        organizer = User.objects.create_user(username="host@example.test", email="host@example.test", password="pass12345", role=User.Role.ORGANIZER)
        profile = OrganizerProfile.objects.create(user=organizer, organization_name="Host", contact_email=organizer.email)
        self.event = Event.objects.create(organizer=profile, title="Paid Event", slug="paid-event", description="Info", category=Event.Category.TECHNICAL,
            venue="Hall", start_time=timezone.now() + timedelta(days=2), end_time=timezone.now() + timedelta(days=2, hours=2), capacity=10, status=Event.Status.PUBLISHED)
        self.category = TicketCategory.objects.create(event=self.event, name="General", price=Decimal("14.25"), quantity_available=5)
        self.booking = create_booking(attendee=self.user, event_slug=self.event.slug, category_id=self.category.pk, quantity=2, submission_key=__import__("uuid").uuid4())
        self.payment = Payment.objects.create(booking=self.booking, amount=self.booking.total_amount, currency="INR", status=Payment.Status.PENDING, stripe_checkout_session_id="cs_test_eventra")

    def stripe_event(self, event_id="evt_success", event_type="checkout.session.completed", *, status="paid"):
        return {"id": event_id, "type": event_type, "data": {"object": {
            "id": "cs_test_eventra", "client_reference_id": str(self.booking.booking_reference),
            "metadata": {"booking_reference": str(self.booking.booking_reference), "payment_id": str(self.payment.pk)},
            "amount_total": 2850, "currency": "inr", "payment_status": status,
            "payment_intent": "pi_test_eventra",
        }}}

    def test_checkout_uses_server_calculated_amount_and_idempotency(self):
        self.payment.delete()
        with patch("apps.payments.services.stripe.checkout.Session.create", return_value=type("Session", (), {"id": "cs_test_new", "url": "https://checkout.stripe.test/session"})()) as create:
            url = create_checkout_session(booking=self.booking, attendee=self.user, base_url="https://eventra.test")
        self.assertEqual(url, "https://checkout.stripe.test/session")
        args = create.call_args.kwargs
        self.assertEqual(args["line_items"][0]["price_data"]["unit_amount"], 1425)
        self.assertEqual(args["line_items"][0]["quantity"], 2)
        payment = Payment.objects.get(booking=self.booking)
        self.assertEqual(payment.amount, Decimal("28.50"))
        self.assertEqual(payment.stripe_checkout_session_id, "cs_test_new")
        self.assertTrue(args["idempotency_key"].endswith(str(payment.pk)))

    def test_successful_verified_webhook_confirms_booking_and_issues_exact_tickets(self):
        process_webhook_event(self.stripe_event())
        self.booking.refresh_from_db()
        self.payment.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.CONFIRMED)
        self.assertEqual(self.payment.status, Payment.Status.SUCCEEDED)
        self.assertEqual(self.booking.tickets.count(), 2)

    def test_failed_payment_keeps_booking_unconfirmed_and_hold_active(self):
        process_webhook_event({"id": "evt_failed", "type": "payment_intent.payment_failed", "data": {"object": {
            "id": "pi_test_eventra", "metadata": {"payment_id": str(self.payment.pk)},
            "last_payment_error": {"message": "Card declined"},
        }}})
        self.booking.refresh_from_db()
        self.payment.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.PENDING_PAYMENT)
        self.assertEqual(self.payment.status, Payment.Status.FAILED)
        self.assertEqual(self.payment.failure_reason, "Card declined")
        self.assertEqual(self.booking.tickets.count(), 0)
        self.assertIsNone(self.booking.inventory_reservation.released_at)

    def test_cancelled_or_expired_checkout_is_not_confirmation(self):
        process_webhook_event(self.stripe_event(event_id="evt_expired", event_type="checkout.session.expired", status="unpaid"))
        self.booking.refresh_from_db()
        self.payment.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.PENDING_PAYMENT)
        self.assertEqual(self.payment.status, Payment.Status.FAILED)
        self.assertFalse(self.booking.tickets.exists())

    def test_repeated_webhook_is_processed_once(self):
        event = self.stripe_event(event_id="evt_repeat")
        process_webhook_event(event)
        process_webhook_event(event)
        self.assertEqual(PaymentWebhookEvent.objects.filter(stripe_event_id="evt_repeat", processing_status=PaymentWebhookEvent.ProcessingStatus.PROCESSED).count(), 1)
        self.assertEqual(self.booking.tickets.count(), 2)

    @override_settings(STRIPE_WEBHOOK_SECRET="whsec_test_eventra")
    def test_webhook_rejects_bad_signature_and_accepts_signed_event(self):
        body = json.dumps(self.stripe_event(event_id="evt_signed")).encode()
        url = "/payments/stripe/webhook/"
        rejected = self.client.post(url, body, content_type="application/json", HTTP_STRIPE_SIGNATURE="bad")
        self.assertEqual(rejected.status_code, 400)
        timestamp = int(time.time())
        signed = f"{timestamp}.".encode() + body
        signature = hmac.new(b"whsec_test_eventra", signed, hashlib.sha256).hexdigest()
        header = f"t={timestamp},v1={signature}"
        accepted = self.client.post(url, body, content_type="application/json", HTTP_STRIPE_SIGNATURE=header)
        self.assertEqual(accepted.status_code, 200)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.CONFIRMED)

    def test_amount_mismatch_does_not_confirm_booking(self):
        event = self.stripe_event(event_id="evt_amount")
        event["data"]["object"]["amount_total"] = 100
        with self.assertRaises(PaymentUnavailable):
            process_webhook_event(event)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.PENDING_PAYMENT)

    def test_success_after_hold_expiry_records_payment_without_tickets(self):
        InventoryReservation.objects.filter(booking=self.booking).update(expires_at=timezone.now() - timedelta(seconds=1), released_at=timezone.now())
        self.booking.status = Booking.Status.EXPIRED
        self.booking.save(update_fields=["status", "updated_at"])
        process_webhook_event(self.stripe_event(event_id="evt_late"))
        self.booking.refresh_from_db()
        self.payment.refresh_from_db()
        self.assertEqual(self.booking.status, Booking.Status.EXPIRED)
        self.assertEqual(self.payment.status, Payment.Status.SUCCEEDED)
        self.assertIn("manual reconciliation", self.payment.failure_reason)
        self.assertFalse(self.booking.tickets.exists())
