from datetime import timedelta
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.ticketing.models import ActivityLog


class AdministratorDashboardTests(TestCase):
    def setUp(self):
        self.admin = self.make_user("admin@dashboard.test", User.Role.ADMIN)
        self.organizer_user = self.make_user("host@dashboard.test", User.Role.ORGANIZER)
        self.attendee = self.make_user("attendee@dashboard.test", User.Role.ATTENDEE)
        self.profile = OrganizerProfile.objects.create(user=self.organizer_user, organization_name="Campus Hosts", contact_email=self.organizer_user.email)
        self.event = self.make_event("Pending Review", Event.Status.PENDING_REVIEW)

    def make_user(self, email, role):
        return User.objects.create_user(username=email, email=email, password="pass12345", role=role)

    def make_event(self, title, status):
        now = timezone.now()
        return Event.objects.create(organizer=self.profile, title=title, slug=title.lower().replace(" ", "-"), description="Event details",
            category=Event.Category.TECHNICAL, venue="Main Hall", start_time=now + timedelta(days=1), end_time=now + timedelta(days=1, hours=2),
            capacity=100, status=status)

    def test_only_admin_can_view_custom_dashboard_and_admin_site_remains_available(self):
        self.assertRedirects(self.client.get(reverse("dashboard:home")), reverse("accounts:login") + "?next=" + reverse("dashboard:home"))
        self.client.force_login(self.organizer_user)
        self.assertEqual(self.client.get(reverse("dashboard:home")).status_code, 403)
        self.client.force_login(self.admin)
        response = self.client.get(reverse("dashboard:home"))
        self.assertContains(response, "Administrator dashboard")
        self.assertContains(response, "Pending Review")
        self.assertEqual(self.client.get("/admin/login/").status_code, 200)

    def test_event_approval_publishes_and_audits_actor(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("dashboard:event_review", args=[self.event.pk]), {"action": "approve"})
        self.assertRedirects(response, reverse("dashboard:events"))
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.PUBLISHED)
        self.assertEqual(self.event.reviewed_by, self.admin)
        self.assertEqual(ActivityLog.objects.get(action="event.approved").user, self.admin)

    def test_rejection_requires_reason_and_records_audit(self):
        self.client.force_login(self.admin)
        url = reverse("dashboard:event_review", args=[self.event.pk])
        response = self.client.post(url, {"action": "reject", "rejection_reason": "short"})
        self.assertEqual(response.status_code, 200)
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.PENDING_REVIEW)
        response = self.client.post(url, {"action": "reject", "rejection_reason": "Add the required event details."})
        self.assertRedirects(response, reverse("dashboard:events"))
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.REJECTED)
        self.assertEqual(self.event.rejection_reason, "Add the required event details.")
        self.assertEqual(ActivityLog.objects.get(action="event.rejected").entity_id, str(self.event.pk))

    def test_event_status_change_validates_reason_and_audits(self):
        self.event.status = Event.Status.PUBLISHED
        self.event.save(update_fields=["status"])
        self.client.force_login(self.admin)
        response = self.client.post(reverse("dashboard:event_status", args=[self.event.pk]), {"status": Event.Status.CANCELLED, "reason": "Too short"})
        self.assertRedirects(response, reverse("dashboard:event_review", args=[self.event.pk]))
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.PUBLISHED)
        response = self.client.post(reverse("dashboard:event_status", args=[self.event.pk]), {"status": Event.Status.CANCELLED, "reason": "Organizer requested cancellation."})
        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.CANCELLED)
        self.assertEqual(ActivityLog.objects.get(action="event.status_changed").user, self.admin)

    def test_user_role_and_active_state_changes_are_validated_and_audited(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("dashboard:user_detail", args=[self.attendee.pk]), {"role": User.Role.ADMIN, "is_active": "on"})
        self.assertRedirects(response, reverse("dashboard:user_detail", args=[self.attendee.pk]))
        self.attendee.refresh_from_db()
        self.assertEqual(self.attendee.role, User.Role.ADMIN)
        self.assertEqual(ActivityLog.objects.get(action="user.updated").user, self.admin)
        self.client.post(reverse("dashboard:user_detail", args=[self.attendee.pk]), {"role": User.Role.ADMIN})
        self.attendee.refresh_from_db()
        self.assertFalse(self.attendee.is_active)

    def test_administrator_cannot_remove_own_access_or_edit_superuser(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("dashboard:user_detail", args=[self.admin.pk]), {"role": User.Role.ATTENDEE, "is_active": "on"})
        self.assertEqual(response.status_code, 200)
        self.admin.refresh_from_db()
        self.assertEqual(self.admin.role, User.Role.ADMIN)
        superuser = User.objects.create_superuser(username="root@dashboard.test", email="root@dashboard.test", password="pass12345")
        response = self.client.post(reverse("dashboard:user_detail", args=[superuser.pk]), {"role": User.Role.ATTENDEE, "is_active": "on"})
        self.assertEqual(response.status_code, 200)
        superuser.refresh_from_db()
        self.assertTrue(superuser.is_superuser)

    def test_admin_cannot_assign_organizer_role_without_profile(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse("dashboard:user_detail", args=[self.attendee.pk]), {"role": User.Role.ORGANIZER, "is_active": "on"})
        self.assertEqual(response.status_code, 200)
        self.attendee.refresh_from_db()
        self.assertEqual(self.attendee.role, User.Role.ATTENDEE)

    def test_users_organizers_event_overview_and_activity_pages_are_admin_only(self):
        self.client.force_login(self.organizer_user)
        for name, args in (("dashboard:users", []), ("dashboard:organizers", []), ("dashboard:events", []), ("dashboard:activity_logs", []), ("dashboard:event_review", [self.event.pk])):
            self.assertEqual(self.client.get(reverse(name, args=args)).status_code, 403)
        self.client.force_login(self.admin)
        self.assertContains(self.client.get(reverse("dashboard:users")), self.attendee.email)
        self.assertContains(self.client.get(reverse("dashboard:organizers")), "Campus Hosts")
        self.assertContains(self.client.get(reverse("dashboard:events")), "Pending Review")
        self.assertEqual(self.client.get(reverse("dashboard:activity_logs")).status_code, 200)
