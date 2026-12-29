from datetime import timedelta
from decimal import Decimal
from io import BytesIO
from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from apps.attendance.models import AttendanceRecord
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.payments.models import Payment
from apps.ticketing.models import Booking, InventoryReservation, Ticket, TicketCategory

User = get_user_model()


def image_upload(name="banner.png"):
    content = BytesIO()
    Image.new("RGB", (40, 30), "#5940d8").save(content, format="PNG")
    return SimpleUploadedFile(name, content.getvalue(), content_type="image/png")


class OrganizerWorkflowTests(TestCase):
    def setUp(self):
        self.organizer = User.objects.create_user(
            username="host@example.com", email="host@example.com", password="GoodPass!937",
            role=User.Role.ORGANIZER,
        )
        self.profile = OrganizerProfile.objects.create(
            user=self.organizer, organization_name="Robotics Club", contact_email=self.organizer.email,
        )
        self.other_organizer = User.objects.create_user(
            username="other@example.com", email="other@example.com", password="GoodPass!937",
            role=User.Role.ORGANIZER,
        )
        self.other_profile = OrganizerProfile.objects.create(
            user=self.other_organizer, organization_name="Music Club", contact_email=self.other_organizer.email,
        )
        self.attendee = User.objects.create_user(
            username="attendee@example.com", email="attendee@example.com", password="GoodPass!937",
            role=User.Role.ATTENDEE,
        )
        self.admin = User.objects.create_user(
            username="admin@example.com", email="admin@example.com", password="GoodPass!937",
            role=User.Role.ADMIN,
        )
        self.client.force_login(self.organizer)

    def make_event(self, *, owner=None, status=Event.Status.DRAFT, capacity=50, **kwargs):
        title = kwargs.pop("title", "Campus Showcase")
        return Event.objects.create(
            organizer=owner or self.profile, title=title, slug=f"campus-showcase-{Event.objects.count()}",
            description="A campus event", category=Event.Category.CULTURAL, venue="Main Hall",
            start_time=timezone.now() + timedelta(days=5), end_time=timezone.now() + timedelta(days=5, hours=3),
            capacity=capacity, status=status, **kwargs,
        )

    def event_form_data(self, **changes):
        now = timezone.localtime(timezone.now() + timedelta(days=8)).replace(second=0, microsecond=0)
        end = now + timedelta(hours=2)
        data = {
            "title": "Student Arts Night", "description": "Music and visual arts on campus.",
            "category": Event.Category.CULTURAL, "venue": "Auditorium", "venue_address": "North campus",
            "city": "Ahmedabad", "start_time": now.strftime("%Y-%m-%dT%H:%M"),
            "end_time": end.strftime("%Y-%m-%dT%H:%M"), "capacity": "80",
        }
        data.update(changes)
        return data

    def ticket_form_data(self, **changes):
        data = {
            "name": "General", "description": "General entry", "price": "125.50",
            "quantity_available": "20", "is_active": "on",
        }
        data.update(changes)
        return data

    def test_create_event_upload_banner_and_submit_for_review(self):
        with TemporaryDirectory() as media_dir, override_settings(MEDIA_ROOT=media_dir):
            response = self.client.post(
                reverse("organizers:event_create"),
                {**self.event_form_data(), "submit_for_review": "1", "banner_image": image_upload()},
            )
            event = Event.objects.get(title="Student Arts Night")
            self.assertRedirects(response, reverse("organizers:event_detail", args=[event.pk]))
            self.assertEqual(event.organizer, self.profile)
            self.assertEqual(event.status, Event.Status.PENDING_REVIEW)
            self.assertTrue(event.banner_image.storage.exists(event.banner_image.name))
            self.assertContains(self.client.get(reverse("organizers:event_detail", args=[event.pk])), "waiting for administrator review")

    def test_event_banner_must_be_a_supported_image_type(self):
        response = self.client.post(
            reverse("organizers:event_create"),
            {**self.event_form_data(), "banner_image": image_upload("banner.txt")},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "File extension")
        self.assertEqual(Event.objects.count(), 0)

    def test_create_and_submit_draft_with_date_and_capacity_validation(self):
        response = self.client.post(reverse("organizers:event_create"), self.event_form_data())
        event = Event.objects.get(title="Student Arts Night")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(event.status, Event.Status.DRAFT)
        response = self.client.post(reverse("organizers:submit_event", args=[event.pk]))
        event.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(event.status, Event.Status.PENDING_REVIEW)
        invalid = self.client.post(reverse("organizers:event_create"), self.event_form_data(
            end_time="2027-01-01T10:00", start_time="2027-01-01T11:00", capacity="0",
        ))
        self.assertEqual(invalid.status_code, 200)
        self.assertEqual(Event.objects.count(), 1)

    def test_editing_published_event_requires_review_again(self):
        event = self.make_event(status=Event.Status.PUBLISHED, reviewed_by=self.admin, reviewed_at=timezone.now())
        response = self.client.post(reverse("organizers:event_edit", args=[event.pk]), self.event_form_data())
        self.assertRedirects(response, reverse("organizers:event_detail", args=[event.pk]))
        event.refresh_from_db()
        self.assertEqual(event.status, Event.Status.PENDING_REVIEW)
        self.assertIsNone(event.reviewed_by)

    def test_organizer_can_create_edit_and_deactivate_ticket_category(self):
        event = self.make_event(capacity=40)
        response = self.client.post(reverse("organizers:ticket_categories", args=[event.pk]), self.ticket_form_data())
        category = TicketCategory.objects.get(event=event)
        self.assertRedirects(response, reverse("organizers:ticket_categories", args=[event.pk]))
        self.assertEqual(category.price, Decimal("125.50"))
        response = self.client.post(
            reverse("organizers:ticket_category_edit", args=[event.pk, category.pk]),
            self.ticket_form_data(name="VIP", price="250", quantity_available="25"),
        )
        category.refresh_from_db()
        self.assertRedirects(response, reverse("organizers:ticket_categories", args=[event.pk]))
        self.assertEqual(category.name, "VIP")
        response = self.client.post(reverse("organizers:ticket_category_deactivate", args=[event.pk, category.pk]))
        category.refresh_from_db()
        self.assertRedirects(response, reverse("organizers:ticket_categories", args=[event.pk]))
        self.assertFalse(category.is_active)

    def test_ticket_quantity_and_event_capacity_cannot_drop_below_inventory(self):
        event = self.make_event(capacity=30)
        category = TicketCategory.objects.create(event=event, name="General", price=Decimal("10.00"), quantity_available=20)
        booking = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=category, quantity=5,
            unit_price=Decimal("10.00"), total_amount=Decimal("50.00"), status=Booking.Status.CONFIRMED,
        )
        pending = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=category, quantity=3,
            unit_price=Decimal("10.00"), total_amount=Decimal("30.00"), status=Booking.Status.PENDING_PAYMENT,
            hold_expires_at=timezone.now() + timedelta(minutes=10),
        )
        InventoryReservation.objects.create(
            booking=pending, ticket_category=category, quantity=3, expires_at=timezone.now() + timedelta(minutes=10),
        )
        response = self.client.post(
            reverse("organizers:ticket_category_edit", args=[event.pk, category.pk]),
            self.ticket_form_data(quantity_available="7"),
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "8 tickets already sold or held")
        response = self.client.post(reverse("organizers:event_edit", args=[event.pk]), self.event_form_data(capacity="7"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Capacity cannot be below 20")
        category.refresh_from_db()
        self.assertEqual(category.quantity_available, 20)
        self.assertEqual(booking.status, Booking.Status.CONFIRMED)

    def test_organizer_dashboard_sales_registration_and_attendance_are_scoped(self):
        event = self.make_event(capacity=30)
        category = TicketCategory.objects.create(event=event, name="Standard", price=Decimal("20.00"), quantity_available=20)
        booking = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=category, quantity=2,
            unit_price=Decimal("20.00"), total_amount=Decimal("40.00"), status=Booking.Status.CONFIRMED,
        )
        Payment.objects.create(booking=booking, amount=Decimal("40.00"), status=Payment.Status.SUCCEEDED)
        ticket = Ticket.objects.create(booking=booking)
        AttendanceRecord.objects.create(
            ticket=ticket, event=event, checked_in_by=self.organizer, method=AttendanceRecord.Method.QR,
        )
        other_event = self.make_event(owner=self.other_profile, capacity=15, title="Other Club Showcase")
        self.assertEqual(self.client.get(reverse("accounts:organizer_dashboard")).status_code, 200)
        response = self.client.get(reverse("organizers:sales", args=[event.pk]))
        self.assertContains(response, "₹40.00")
        self.assertContains(self.client.get(reverse("organizers:registrations", args=[event.pk])), self.attendee.email)
        self.assertContains(self.client.get(reverse("organizers:attendance", args=[event.pk])), "QR")
        self.assertNotContains(self.client.get(reverse("organizers:event_list")), other_event.title)

    def test_attendee_cannot_access_organizer_pages(self):
        self.client.force_login(self.attendee)
        response = self.client.get(reverse("organizers:event_list"))
        self.assertEqual(response.status_code, 403)

    def test_organizer_cannot_view_or_modify_another_organizers_event(self):
        event = self.make_event(owner=self.other_profile)
        urls = [
            reverse("organizers:event_detail", args=[event.pk]),
            reverse("organizers:event_edit", args=[event.pk]),
            reverse("organizers:ticket_categories", args=[event.pk]),
            reverse("organizers:registrations", args=[event.pk]),
            reverse("organizers:sales", args=[event.pk]),
            reverse("organizers:attendance", args=[event.pk]),
        ]
        for url in urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 404, url)
        response = self.client.post(reverse("organizers:event_edit", args=[event.pk]), self.event_form_data(title="Taken over"))
        self.assertEqual(response.status_code, 404)
        event.refresh_from_db()
        self.assertEqual(event.title, "Campus Showcase")

