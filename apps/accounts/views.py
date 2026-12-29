from functools import wraps

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from apps.organizers.models import OrganizerProfile

from .forms import (
    EmailAuthenticationForm,
    OrganizerProfileForm,
    OrganizerRegistrationForm,
    ProfileForm,
    RegistrationForm,
)
from .models import User


def role_dashboard_url(user):
    return {
        User.Role.ATTENDEE: "accounts:attendee_dashboard",
        User.Role.ORGANIZER: "accounts:organizer_dashboard",
        User.Role.ADMIN: "accounts:admin_dashboard",
    }.get(user.role, "events:home")


def safe_next_url(request, candidate):
    if candidate and url_has_allowed_host_and_scheme(candidate, {request.get_host()}, require_https=request.is_secure()):
        return candidate
    return None


def register(request: HttpRequest, *, organizer=False) -> HttpResponse:
    form_class = OrganizerRegistrationForm if organizer else RegistrationForm
    role = User.Role.ORGANIZER if organizer else User.Role.ATTENDEE
    if request.user.is_authenticated:
        return redirect(role_dashboard_url(request.user))
    form = form_class(request.POST if request.method == "POST" else None, role=role)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                user = form.save()
                if organizer:
                    OrganizerProfile.objects.create(
                        user=user,
                        organization_name=form.cleaned_data["organization_name"],
                        description=form.cleaned_data["description"],
                        contact_email=form.cleaned_data["contact_email"],
                    )
        except IntegrityError:
            form.add_error("email", "An account with this email already exists.")
        else:
            messages.success(request, "Your account is ready. Please log in.")
            return redirect("accounts:login")
    return render(request, "accounts/register.html", {"form": form, "organizer": organizer})


def login_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect(role_dashboard_url(request.user))
    form = EmailAuthenticationForm(request, data=request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        destination = safe_next_url(request, request.POST.get("next") or request.GET.get("next"))
        return redirect(destination or role_dashboard_url(request.user))
    return render(request, "accounts/login.html", {"form": form, "next": safe_next_url(request, request.GET.get("next")) or ""})


def role_required(role):
    def decorate(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if request.user.role != role:
                return render(request, "403.html", status=403)
            return view(request, *args, **kwargs)

        return wrapped

    return decorate


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    organizer_profile = None
    submitted_data = request.POST if request.method == "POST" else None
    profile_form = ProfileForm(submitted_data, instance=request.user, prefix="user")
    organization_form = None
    if request.user.role == User.Role.ORGANIZER:
        organizer_profile = OrganizerProfile.objects.filter(user=request.user).first()
        if organizer_profile is None:
            return render(request, "403.html", status=403)
        organization_form = OrganizerProfileForm(
            submitted_data, instance=organizer_profile, prefix="organization"
        )
    if request.method == "POST":
        profile_valid = profile_form.is_valid()
        organization_valid = organization_form.is_valid() if organization_form else True
        valid = profile_valid and organization_valid
        if valid:
            try:
                with transaction.atomic():
                    profile_form.save()
                    if organization_form:
                        organization_form.save()
            except IntegrityError:
                profile_form.add_error("email", "An account with this email already exists.")
            else:
                messages.success(request, "Your profile was updated.")
                return redirect("accounts:profile")
    return render(request, "accounts/profile.html", {
        "form": profile_form, "organization_form": organization_form,
        "organizer_profile": organizer_profile,
    })


@role_required(User.Role.ATTENDEE)
def attendee_dashboard(request: HttpRequest) -> HttpResponse:
    bookings = request.user.bookings.select_related("event", "ticket_category").order_by("-created_at")
    return render(request, "accounts/dashboard.html", {
        "dashboard_role": "Attendee",
        "booking_count": bookings.filter(status="CONFIRMED").count(),
        "ticket_count": request.user.bookings.filter(status="CONFIRMED", tickets__status="ACTIVE").count(),
        "recent_bookings": bookings[:5],
    })


@role_required(User.Role.ORGANIZER)
def organizer_dashboard(request: HttpRequest) -> HttpResponse:
    from apps.organizers.views import dashboard

    return dashboard(request)


@role_required(User.Role.ADMIN)
def admin_dashboard(request: HttpRequest) -> HttpResponse:
    from apps.dashboard.views import dashboard

    return dashboard(request)


@login_required
def dashboard_redirect(request: HttpRequest) -> HttpResponse:
    return redirect(role_dashboard_url(request.user))
