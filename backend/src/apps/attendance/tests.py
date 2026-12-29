from datetime import timedelta
from decimal import Decimal
import uuid

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.ticketing.models import Booking, Ticket, TicketCategory
from apps.ticketing.services import create_booking

from .models import AttendanceRecord
from .services import check_in_ticket, qr_data_url


class AttendanceWorkflowTests(TestCase):
    def setUp(self):
        self.attendee = User.objects.create_user(username="attendee@attendance.test", email="attendee@attendance.test", password="pass12345", role=User.Role.ATTENDEE)
        self.organizer = User.objects.create_user(username="organizer@attendance.test", email="organizer@attendance.test", password="pass12345", role=User.Role.ORGANIZER)
        self.other_organizer = User.objects.create_user(username="other@attendance.test", email="other@attendance.test", password="pass12345", role=User.Role.ORGANIZER)
        self.profile = OrganizerProfile.objects.create(user=self.organizer, organization_name="Host", contact_email=self.organizer.email)
        self.other_profile = OrganizerProfile.objects.create(user=self.other_organizer, organization_name="Other", contact_email=self.other_organizer.email)
        self.event = self.make_event(self.profile, "event-checkin")
        self.other_event = self.make_event(self.other_profile, "other-checkin")
        self.category = TicketCategory.objects.create(event=self.event, name="General", price=Decimal("0.00"), quantity_available=10)
        self.booking = create_booking(attendee=self.attendee, event_slug=self.event.slug, category_id=self.category.pk,
            quantity=2, submission_key=uuid.uuid4())
        self.ticket = self.booking.tickets.first()

    def make_event(self, profile, slug):
        now = timezone.now()
        return Event.objects.create(organizer=profile, title=slug, slug=slug, description="Info", category=Event.Category.TECHNICAL,
            venue="Hall", start_time=now + timedelta(days=1), end_time=now + timedelta(days=1, hours=2), capacity=20, status=Event.Status.PUBLISHED)

    def test_ticket_qr_is_a_png_data_url_containing_no_profile_data(self):
        data = qr_data_url(self.ticket.verification_token)
        self.assertTrue(data.startswith("data:image/png;base64,"))
        self.assertNotIn(self.attendee.email, data)

    def test_check_in_records_attendance_and_marks_ticket_used(self):
        result = check_in_ticket(event=self.event, identifier=self.ticket.verification_token, user=self.organizer, method=AttendanceRecord.Method.QR)
        self.assertTrue(result["ok"])
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, Ticket.Status.USED)
        self.assertEqual(AttendanceRecord.objects.filter(ticket=self.ticket).count(), 1)
        self.assertEqual(result["record"].event_id, self.event.pk)

    def test_bad_code_is_rejected_without_attendance(self):
        result = check_in_ticket(event=self.event, identifier="not-a-real-token", user=self.organizer, method=AttendanceRecord.Method.QR)
        self.assertEqual(result["code"], "INVALID")
        self.assertFalse(AttendanceRecord.objects.exists())

    def test_wrong_event_ticket_is_rejected(self):
        result = check_in_ticket(event=self.other_event, identifier=str(self.ticket.ticket_reference), user=self.other_organizer, method=AttendanceRecord.Method.MANUAL)
        self.assertEqual(result["code"], "WRONG_EVENT")
        self.assertFalse(AttendanceRecord.objects.exists())

    def test_pending_booking_and_void_ticket_are_rejected(self):
        paid_category = TicketCategory.objects.create(event=self.event, name="Paid", price=Decimal("2.00"), quantity_available=2)
        pending = create_booking(attendee=self.attendee, event_slug=self.event.slug, category_id=paid_category.pk, quantity=1, submission_key=uuid.uuid4())
        pending_ticket = Ticket.objects.create(booking=pending)
        self.assertEqual(check_in_ticket(event=self.event, identifier=str(pending_ticket.ticket_reference), user=self.organizer, method=AttendanceRecord.Method.MANUAL)["code"], "UNCONFIRMED")
        self.ticket.status = Ticket.Status.VOID
        self.ticket.save(update_fields=["status"])
        self.assertEqual(check_in_ticket(event=self.event, identifier=self.ticket.verification_token, user=self.organizer, method=AttendanceRecord.Method.QR)["code"], "INVALID")

    def test_already_used_ticket_cannot_be_checked_in_again(self):
        check_in_ticket(event=self.event, identifier=self.ticket.verification_token, user=self.organizer, method=AttendanceRecord.Method.QR)
        repeated = check_in_ticket(event=self.event, identifier=self.ticket.verification_token, user=self.organizer, method=AttendanceRecord.Method.QR)
        self.assertEqual(repeated["code"], "ALREADY_USED")
        self.assertEqual(AttendanceRecord.objects.filter(ticket=self.ticket).count(), 1)

    def test_organizer_can_search_booking_and_manually_check_each_ticket(self):
        self.client.force_login(self.organizer)
        url = reverse("attendance:manual_lookup", args=[self.event.pk])
        response = self.client.post(url, {"identifier": str(self.booking.booking_reference)})
        self.assertContains(response, str(self.ticket.ticket_reference))
        response = self.client.post(url, {"identifier": str(self.ticket.ticket_reference)})
        self.assertContains(response, "SUCCESS")
        record = AttendanceRecord.objects.get(ticket=self.ticket)
        self.assertEqual(record.method, AttendanceRecord.Method.MANUAL)

    def test_scanner_is_owner_scoped_and_requires_organizer_role(self):
        self.client.force_login(self.other_organizer)
        self.assertEqual(self.client.get(reverse("attendance:scanner", args=[self.event.pk])).status_code, 404)
        self.client.force_login(self.attendee)
        self.assertEqual(self.client.get(reverse("attendance:scanner", args=[self.event.pk])).status_code, 403)

    def test_scanner_endpoint_verifies_token_for_selected_event(self):
        self.client.force_login(self.organizer)
        response = self.client.post(reverse("attendance:verify", args=[self.event.pk]), data='{"code":"' + self.ticket.verification_token + '"}', content_type="application/json")
        self.assertEqual(response.json()["code"], "SUCCESS")
        response = self.client.post(reverse("attendance:verify", args=[self.event.pk]), data='{"code":"' + self.ticket.verification_token + '"}', content_type="application/json")
        self.assertEqual(response.json()["code"], "ALREADY_USED")
