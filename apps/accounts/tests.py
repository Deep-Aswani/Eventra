from urllib.parse import urlparse

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.organizers.models import OrganizerProfile

User = get_user_model()


class AuthenticationFlowTests(TestCase):
    def setUp(self):
        self.attendee = User.objects.create_user(
            username="attendee@example.com", email="attendee@example.com", password="GoodPass!937",
            role=User.Role.ATTENDEE, first_name="Attendee",
        )
        self.organizer = User.objects.create_user(
            username="organizer@example.com", email="organizer@example.com", password="GoodPass!937",
            role=User.Role.ORGANIZER,
        )
        OrganizerProfile.objects.create(
            user=self.organizer, organization_name="Campus Club", contact_email=self.organizer.email,
        )
        self.admin = User.objects.create_user(
            username="admin@example.com", email="admin@example.com", password="GoodPass!937",
            role=User.Role.ADMIN,
        )

    def test_attendee_registration_hashes_password_and_never_accepts_role(self):
        response = self.client.post(reverse("accounts:register"), {
            "first_name": "New", "last_name": "Member", "email": " NEW@EXAMPLE.COM ",
            "password1": "A-Valid-Password-839!", "password2": "A-Valid-Password-839!",
            "role": User.Role.ADMIN,
        })
        self.assertRedirects(response, reverse("accounts:login"))
        user = User.objects.get(email="new@example.com")
        self.assertEqual(user.role, User.Role.ATTENDEE)
        self.assertNotEqual(user.password, "A-Valid-Password-839!")
        self.assertTrue(user.check_password("A-Valid-Password-839!"))

    def test_organizer_registration_creates_profile_atomically(self):
        response = self.client.post(reverse("accounts:organizer_register"), {
            "first_name": "Host", "last_name": "User", "email": "host@example.com",
            "organization_name": "Robotics Club", "description": "Builds robots",
            "contact_email": "club@example.com", "password1": "A-Valid-Password-839!",
            "password2": "A-Valid-Password-839!",
        })
        self.assertRedirects(response, reverse("accounts:login"))
        user = User.objects.get(email="host@example.com")
        self.assertEqual(user.role, User.Role.ORGANIZER)
        self.assertEqual(user.organizer_profile.organization_name, "Robotics Club")

    def test_registration_rejects_duplicate_email_and_weak_password(self):
        response = self.client.post(reverse("accounts:register"), {
            "first_name": "Duplicate", "last_name": "Person", "email": self.attendee.email.upper(),
            "password1": "pass", "password2": "pass",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")
        self.assertEqual(User.objects.filter(email__iexact=self.attendee.email).count(), 1)

    def test_login_uses_email_and_redirects_by_role(self):
        for user, destination in (
            (self.attendee, reverse("accounts:attendee_dashboard")),
            (self.organizer, reverse("accounts:organizer_dashboard")),
            (self.admin, reverse("accounts:admin_dashboard")),
        ):
            self.client.logout()
            response = self.client.post(reverse("accounts:login"), {
                "username": user.email.upper(), "password": "GoodPass!937",
            })
            self.assertRedirects(response, destination)
            self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_login_rejects_bad_and_inactive_credentials_without_authenticating(self):
        response = self.client.post(reverse("accounts:login"), {
            "username": self.attendee.email, "password": "wrong",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a valid email address and password")
        self.assertNotIn("_auth_user_id", self.client.session)
        self.attendee.is_active = False
        self.attendee.save(update_fields=["is_active"])
        response = self.client.post(reverse("accounts:login"), {
            "username": self.attendee.email, "password": "GoodPass!937",
        })
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_preserves_safe_next_and_rejects_external_next(self):
        response = self.client.post(reverse("accounts:login") + "?next=%2Fcheckout%2Fabc%2F", {
            "username": self.attendee.email, "password": "GoodPass!937", "next": "/checkout/abc/",
        })
        self.assertRedirects(response, "/checkout/abc/", fetch_redirect_response=False)
        self.client.logout()
        response = self.client.post(reverse("accounts:login"), {
            "username": self.attendee.email, "password": "GoodPass!937", "next": "https://evil.example/",
        })
        self.assertRedirects(response, reverse("accounts:attendee_dashboard"))

    def test_logout_requires_post_and_ends_session(self):
        self.client.force_login(self.attendee)
        response = self.client.get(reverse("accounts:logout"))
        self.assertEqual(response.status_code, 405)
        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("events:home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_password_reset_emails_link_and_changes_password(self):
        with self.settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend"):
            response = self.client.post(reverse("accounts:password_reset"), {"email": self.attendee.email})
            self.assertRedirects(response, reverse("accounts:password_reset_done"))
            from django.core import mail
            self.assertEqual(len(mail.outbox), 1)
            link = next(line for line in mail.outbox[0].body.splitlines() if "/reset/" in line)
            path = urlparse(link).path
            response = self.client.get(path, follow=True)
            self.assertEqual(response.status_code, 200)
            confirm_url = urlparse(response.redirect_chain[-1][0]).path if response.redirect_chain else path
            response = self.client.post(confirm_url, {
                "new_password1": "BrandNewPassword!948", "new_password2": "BrandNewPassword!948",
            })
            self.assertRedirects(response, reverse("accounts:password_reset_complete"))
            self.attendee.refresh_from_db()
            self.assertTrue(self.attendee.check_password("BrandNewPassword!948"))

    def test_unknown_email_password_reset_is_generic(self):
        response = self.client.post(reverse("accounts:password_reset"), {"email": "missing@example.com"})
        self.assertRedirects(response, reverse("accounts:password_reset_done"))

    def test_profile_updates_allowed_fields_without_changing_role(self):
        self.client.force_login(self.attendee)
        response = self.client.post(reverse("accounts:profile"), {
            "user-first_name": "Updated", "user-last_name": "Name", "user-email": self.attendee.email,
            "role": User.Role.ADMIN,
        })
        self.assertRedirects(response, reverse("accounts:profile"))
        self.attendee.refresh_from_db()
        self.assertEqual(self.attendee.first_name, "Updated")
        self.assertEqual(self.attendee.role, User.Role.ATTENDEE)

    def test_profile_rejects_duplicate_email_and_organizer_can_edit_org(self):
        self.client.force_login(self.attendee)
        response = self.client.post(reverse("accounts:profile"), {
            "user-first_name": "Attendee", "user-last_name": "", "user-email": self.organizer.email,
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "already exists")
        self.client.force_login(self.organizer)
        response = self.client.post(reverse("accounts:profile"), {
            "user-first_name": "", "user-last_name": "", "user-email": self.organizer.email,
            "organization-organization_name": "Updated Club", "organization-description": "Now active",
            "organization-contact_email": "newclub@example.com",
        })
        self.assertRedirects(response, reverse("accounts:profile"))
        self.organizer.organizer_profile.refresh_from_db()
        self.assertEqual(self.organizer.organizer_profile.organization_name, "Updated Club")

    def test_unauthenticated_protected_route_redirects_and_csrf_is_enforced(self):
        response = self.client.get(reverse("accounts:attendee_dashboard"))
        self.assertRedirects(response, reverse("accounts:login") + "?next=" + reverse("accounts:attendee_dashboard"))
        csrf_client = self.client_class(enforce_csrf_checks=True)
        response = csrf_client.post(reverse("accounts:login"), {"username": self.attendee.email, "password": "GoodPass!937"})
        self.assertEqual(response.status_code, 403)

    def test_role_permissions_return_403_and_dashboard_redirects_by_role(self):
        for user, own_dashboard, forbidden_dashboard in (
            (self.attendee, "accounts:attendee_dashboard", "accounts:organizer_dashboard"),
            (self.organizer, "accounts:organizer_dashboard", "accounts:admin_dashboard"),
            (self.admin, "accounts:admin_dashboard", "accounts:attendee_dashboard"),
        ):
            self.client.force_login(user)
            self.assertRedirects(self.client.get(reverse("accounts:dashboard")), reverse(own_dashboard))
            self.assertEqual(self.client.get(reverse(forbidden_dashboard)).status_code, 403)

    def test_organizer_profile_is_not_accessible_to_attendee(self):
        self.client.force_login(self.attendee)
        self.assertEqual(self.client.get(reverse("accounts:organizer_dashboard")).status_code, 403)
