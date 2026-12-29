from datetime import timedelta
from decimal import Decimal
import uuid

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.ticketing.models import Booking, InventoryReservation, Ticket, TicketCategory
from apps.ticketing.services import BookingUnavailable, create_booking, release_expired_reservations


class BookingWorkflowTests(TestCase):
    def setUp(self):
        self.attendee = User.objects.create_user(username="attendee@example.test", email="attendee@example.test", password="pass12345", role=User.Role.ATTENDEE)
        self.other = User.objects.create_user(username="other@example.test", email="other@example.test", password="pass12345", role=User.Role.ATTENDEE)
        self.organizer = User.objects.create_user(username="org@example.test", email="org@example.test", password="pass12345", role=User.Role.ORGANIZER)
        profile = OrganizerProfile.objects.create(user=self.organizer, organization_name="Org", contact_email="org@example.test")
        self.event = Event.objects.create(organizer=profile, title="Live Event", slug="live-event", description="Details", category=Event.Category.TECHNICAL,
            venue="Hall", start_time=timezone.now() + timedelta(days=2), end_time=timezone.now() + timedelta(days=2, hours=2),
            capacity=20, status=Event.Status.PUBLISHED)
        self.category = TicketCategory.objects.create(event=self.event, name="Standard", price=Decimal("12.50"), quantity_available=5)

    def book(self, user=None, quantity=1, key=None):
        return create_booking(attendee=user or self.attendee, event_slug=self.event.slug, category_id=self.category.pk,
            quantity=quantity, submission_key=key or uuid.uuid4())

    def test_free_booking_uses_server_price_and_issues_tickets(self):
        self.category.price = Decimal("0.00")
        self.category.save()
        self.client.force_login(self.attendee)
        response = self.client.post(reverse("ticketing:book_event", args=[self.event.slug]), {
            "ticket_category": self.category.pk, "quantity": 2, "submission_key": uuid.uuid4(), "total_amount": "999999", "available": 999
        })
        booking = Booking.objects.get()
        self.assertRedirects(response, reverse("ticketing:booking_detail", args=[booking.booking_reference]))
        self.assertEqual(booking.total_amount, Decimal("0.00"))
        self.assertEqual(booking.status, Booking.Status.CONFIRMED)
        self.assertEqual(booking.tickets.count(), 2)

    def test_paid_booking_reserves_inventory_without_issuing_tickets(self):
        booking = self.book(quantity=3)
        hold = booking.inventory_reservation
        self.assertEqual(booking.status, Booking.Status.PENDING_PAYMENT)
        self.assertEqual(booking.total_amount, Decimal("37.50"))
        self.assertEqual(hold.quantity, 3)
        self.assertGreater(hold.expires_at, timezone.now())
        self.assertFalse(booking.tickets.exists())

    def test_duplicate_submission_returns_original_booking(self):
        key = uuid.uuid4()
        first = self.book(quantity=2, key=key)
        retry = self.book(quantity=4, key=key)
        self.assertEqual(first.pk, retry.pk)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(InventoryReservation.objects.count(), 1)

    def test_expiry_releases_hold_and_preserves_booking(self):
        booking = self.book(quantity=3)
        hold = booking.inventory_reservation
        InventoryReservation.objects.filter(pk=hold.pk).update(expires_at=timezone.now() - timedelta(seconds=1))
        self.assertEqual(release_expired_reservations(), 1)
        booking.refresh_from_db()
        hold.refresh_from_db()
        self.assertEqual(booking.status, Booking.Status.EXPIRED)
        self.assertIsNotNone(hold.released_at)
        self.assertEqual(self.book(quantity=5).quantity, 5)

    def test_overbooking_is_rejected_after_live_hold(self):
        self.book(quantity=4)
        with self.assertRaisesMessage(BookingUnavailable, "requested quantity"):
            self.book(quantity=2, user=self.other)

    def test_history_and_ticket_are_owner_scoped(self):
        self.category.price = Decimal("0.00")
        self.category.save()
        booking = self.book()
        ticket = booking.tickets.first()
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse("ticketing:booking_detail", args=[booking.booking_reference])).status_code, 404)
        self.assertEqual(self.client.get(reverse("ticketing:ticket_detail", args=[ticket.ticket_reference])).status_code, 404)

    def test_non_attendee_cannot_submit(self):
        self.client.force_login(self.organizer)
        response = self.client.post(reverse("ticketing:book_event", args=[self.event.slug]), {})
        self.assertEqual(response.status_code, 403)
