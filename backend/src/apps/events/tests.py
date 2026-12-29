from datetime import datetime, time, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.organizers.models import OrganizerProfile
from apps.ticketing.models import Booking, InventoryReservation, TicketCategory

from .models import Event

User = get_user_model()


class PublicEventDiscoveryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.organizer = User.objects.create_user(
            username="host@example.com", email="host@example.com", password="GoodPass!937",
            role=User.Role.ORGANIZER,
        )
        cls.profile = OrganizerProfile.objects.create(
            user=cls.organizer, organization_name="Arts Collective", contact_email=cls.organizer.email,
            description="A student arts group.",
        )
        cls.attendee = User.objects.create_user(
            username="visitor@example.com", email="visitor@example.com", password="GoodPass!937",
            role=User.Role.ATTENDEE,
        )

    def make_event(self, title, *, status=Event.Status.PUBLISHED, category=Event.Category.CULTURAL, days=5, **kwargs):
        start = kwargs.pop("start_time", timezone.now() + timedelta(days=days))
        end = kwargs.pop("end_time", start + timedelta(hours=3))
        return Event.objects.create(
            organizer=self.profile, title=title, slug=title.lower().replace(" ", "-"),
            description=f"Come to {title} for music, art, and campus fun.", category=category,
            venue="Student Centre", venue_address="North campus", city="Ahmedabad",
            start_time=start, end_time=end, capacity=100,
            status=status, **kwargs,
        )

    def test_homepage_shows_published_featured_and_upcoming_events(self):
        featured = self.make_event("Arts Showcase", days=2)
        upcoming = self.make_event("Robotics Workshop", category=Event.Category.WORKSHOP, days=4)
        self.make_event("Private Draft", status=Event.Status.DRAFT)
        self.make_event("Waiting Review", status=Event.Status.PENDING_REVIEW)
        TicketCategory.objects.create(event=featured, name="General", price=Decimal("25.00"), quantity_available=30)
        response = self.client.get(reverse("events:home"))
        self.assertContains(response, featured.title)
        self.assertContains(response, upcoming.title)
        self.assertContains(response, "From ₹25.00")
        self.assertNotContains(response, "Private Draft")
        self.assertNotContains(response, "Waiting Review")

    def test_listing_searches_and_filters_only_published_upcoming_events(self):
        arts = self.make_event("Evening Arts Festival")
        workshop = self.make_event("Design Workshop", category=Event.Category.WORKSHOP)
        self.make_event("Old Arts Festival", days=-8)
        self.make_event("Hidden Arts Festival", status=Event.Status.REJECTED, rejection_reason="Needs changes")
        response = self.client.get(reverse("events:event_list"), {"q": "arts", "category": Event.Category.CULTURAL})
        self.assertEqual(response.context["result_count"], 1)
        self.assertContains(response, arts.title)
        self.assertNotContains(response, workshop.title)
        self.assertNotContains(response, "Hidden Arts Festival")
        response = self.client.get(reverse("events:event_list"), {"q": "design", "category": Event.Category.WORKSHOP})
        self.assertContains(response, workshop.title)
        self.assertEqual(response.context["selected_category"], Event.Category.WORKSHOP)

    def test_listing_date_filters_cover_local_days_and_the_current_weekend(self):
        now = timezone.now()
        today = timezone.localdate(now)
        tz = timezone.get_current_timezone()
        today_event = self.make_event("Today Gathering", start_time=now + timedelta(hours=1))
        ended_today_event = self.make_event(
            "Ended Today Gathering", start_time=now - timedelta(hours=3), end_time=now - timedelta(hours=1),
        )
        tomorrow_start = timezone.make_aware(datetime.combine(today + timedelta(days=1), time(10)), tz)
        tomorrow_event = self.make_event("Tomorrow Gathering", start_time=tomorrow_start)
        weekday = today.weekday()
        saturday = today if weekday == 5 else today - timedelta(days=1) if weekday == 6 else today + timedelta(days=5 - weekday)
        weekend_start = timezone.make_aware(datetime.combine(saturday, time(10)), tz)
        if weekend_start <= now:
            weekend_start = now + timedelta(hours=1)
        weekend_event = self.make_event("Weekend Gathering", start_time=weekend_start)
        monday_start = timezone.make_aware(datetime.combine(saturday + timedelta(days=2), time(10)), tz)
        next_week_event = self.make_event("Next Week Gathering", start_time=monday_start)

        response = self.client.get(reverse("events:event_list"), {"date": "today"})
        self.assertEqual(list(response.context["page_obj"].object_list), [today_event])
        self.assertNotIn(ended_today_event, response.context["page_obj"].object_list)
        response = self.client.get(reverse("events:event_list"), {"date": "tomorrow"})
        self.assertEqual(list(response.context["page_obj"].object_list), [tomorrow_event])
        response = self.client.get(reverse("events:event_list"), {"date": "weekend"})
        self.assertEqual(list(response.context["page_obj"].object_list), [weekend_event])
        response = self.client.get(reverse("events:event_list"), {
            "date": "today", "category": Event.Category.CULTURAL, "q": "Today",
        })
        self.assertEqual(list(response.context["page_obj"].object_list), [today_event])
        self.assertEqual(response.context["date_label"], "Today")
        self.assertNotIn(next_week_event, response.context["page_obj"].object_list)

    def test_event_detail_is_hidden_until_published(self):
        event = self.make_event("Unreleased Showcase", status=Event.Status.DRAFT)
        self.assertEqual(self.client.get(reverse("events:event_detail", args=[event.slug])).status_code, 404)

    def test_event_detail_shows_organizer_schedule_and_live_ticket_availability(self):
        event = self.make_event("Open Air Concert")
        general = TicketCategory.objects.create(
            event=event, name="General", description="Entry to the show", price=Decimal("40.00"),
            quantity_available=12,
        )
        TicketCategory.objects.create(
            event=event, name="Sold out tier", price=Decimal("10.00"), quantity_available=1, is_active=False,
        )
        confirmed = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=general, quantity=4,
            unit_price=Decimal("40.00"), total_amount=Decimal("160.00"), status=Booking.Status.CONFIRMED,
        )
        pending = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=general, quantity=3,
            unit_price=Decimal("40.00"), total_amount=Decimal("120.00"), status=Booking.Status.PENDING_PAYMENT,
            hold_expires_at=timezone.now() + timedelta(minutes=10),
        )
        InventoryReservation.objects.create(
            booking=pending, ticket_category=general, quantity=3, expires_at=timezone.now() + timedelta(minutes=10),
        )
        expired = Booking.objects.create(
            attendee=self.attendee, event=event, ticket_category=general, quantity=2,
            unit_price=Decimal("40.00"), total_amount=Decimal("80.00"), status=Booking.Status.PENDING_PAYMENT,
            hold_expires_at=timezone.now() - timedelta(minutes=1),
        )
        InventoryReservation.objects.create(
            booking=expired, ticket_category=general, quantity=2, expires_at=timezone.now() - timedelta(minutes=1),
        )
        response = self.client.get(reverse("events:event_detail", args=[event.slug]))
        self.assertContains(response, "Arts Collective")
        self.assertContains(response, "Student Centre")
        self.assertContains(response, "₹40.00")
        self.assertContains(response, "5 left")
        self.assertNotContains(response, "Sold out tier")
        self.assertEqual(confirmed.quantity, 4)

    def test_anonymous_event_detail_shows_login_and_registration_prompts(self):
        event = self.make_event("Campus Cinema")
        TicketCategory.objects.create(event=event, name="Entry", price=Decimal("0.00"), quantity_available=20)
        response = self.client.get(reverse("events:event_detail", args=[event.slug]))
        self.assertContains(response, reverse("accounts:login") + "?next=")
        self.assertContains(response, "Create an account")
        self.assertContains(response, "Free")
        self.client.force_login(self.attendee)
        response = self.client.get(reverse("events:event_detail", args=[event.slug]))
        self.assertNotContains(response, "Log in to continue")

    def test_listing_paginates_and_preserves_search_filter(self):
        for index in range(13):
            self.make_event(f"Workshop {index:02d}", category=Event.Category.WORKSHOP, days=index + 1)
        response = self.client.get(reverse("events:event_list"), {"q": "workshop", "category": Event.Category.WORKSHOP})
        self.assertEqual(response.context["result_count"], 13)
        self.assertEqual(len(response.context["page_obj"].object_list), 12)
        self.assertContains(response, "category=WORKSHOP&amp;page=2")
