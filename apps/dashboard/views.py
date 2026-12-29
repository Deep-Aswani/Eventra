from django.contrib import messages
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Count, Q, Sum
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.accounts.models import User
from apps.accounts.views import role_required
from apps.attendance.models import AttendanceRecord
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile
from apps.payments.models import Payment
from apps.ticketing.models import ActivityLog, Booking

from .forms import AdminUserForm, EventReviewForm, EventStatusForm


def _ip(request):
    return request.META.get("REMOTE_ADDR") or None


def audit(request, action, entity, description):
    ActivityLog.objects.create(user=request.user, action=action, entity_type=entity.__class__.__name__,
        entity_id=str(entity.pk), description=description, ip_address=_ip(request))


@role_required(User.Role.ADMIN)
def dashboard(request: HttpRequest) -> HttpResponse:
    today = timezone.localdate()
    return render(request, "dashboard/admin_dashboard.html", {
        "stats": {
            "users": User.objects.count(),
            "attendees": User.objects.filter(role=User.Role.ATTENDEE).count(),
            "organizers": OrganizerProfile.objects.count(),
            "events": Event.objects.count(),
            "pending_events": Event.objects.filter(status=Event.Status.PENDING_REVIEW).count(),
            "published_events": Event.objects.filter(status=Event.Status.PUBLISHED).count(),
            "confirmed_bookings": Booking.objects.filter(status=Booking.Status.CONFIRMED).count(),
            "gross_sales": Payment.objects.filter(status=Payment.Status.SUCCEEDED).aggregate(total=Sum("amount"))["total"] or 0,
            "check_ins_today": AttendanceRecord.objects.filter(checked_in_at__date=today).count(),
        },
        "pending": Event.objects.filter(status=Event.Status.PENDING_REVIEW).select_related("organizer__user").order_by("created_at")[:8],
        "recent_activity": ActivityLog.objects.select_related("user").order_by("-created_at")[:8],
    })


@role_required(User.Role.ADMIN)
def users(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()[:100]
    role = request.GET.get("role", "")
    records = User.objects.all().order_by("-date_joined")
    if query:
        records = records.filter(Q(email__icontains=query) | Q(first_name__icontains=query) | Q(last_name__icontains=query))
    if role in User.Role.values:
        records = records.filter(role=role)
    else:
        role = ""
    page_obj = Paginator(records, 25).get_page(request.GET.get("page"))
    return render(request, "dashboard/users.html", {"page_obj": page_obj, "query": query, "selected_role": role, "roles": User.Role.choices})


@role_required(User.Role.ADMIN)
def user_detail(request: HttpRequest, user_id: int) -> HttpResponse:
    account = get_object_or_404(User, pk=user_id)
    form = AdminUserForm(request.POST or None, instance=account)
    if request.method == "POST":
        if account.is_superuser:
            form.add_error(None, "Manage Django superusers in Django Admin.")
        elif form.is_valid():
            if account.pk == request.user.pk and (form.cleaned_data["role"] != User.Role.ADMIN or not form.cleaned_data["is_active"]):
                form.add_error(None, "You cannot deactivate or remove your own administrator access.")
            else:
                with transaction.atomic():
                    account = User.objects.select_for_update().get(pk=account.pk)
                    old_role, old_active = account.role, account.is_active
                    account.role = form.cleaned_data["role"]
                    account.is_active = form.cleaned_data["is_active"]
                    account.save(update_fields=["role", "is_active"])
                    changes = []
                    if old_role != account.role:
                        changes.append(f"role {old_role} -> {account.role}")
                    if old_active != account.is_active:
                        changes.append(f"active {old_active} -> {account.is_active}")
                    if changes:
                        audit(request, "user.updated", account, "; ".join(changes))
                messages.success(request, "User account updated." if changes else "No account changes were needed.")
                return redirect("dashboard:user_detail", user_id=account.pk)
    profile = OrganizerProfile.objects.filter(user=account).first()
    event_count = profile.events.count() if profile else 0
    return render(request, "dashboard/user_detail.html", {"account": account, "form": form, "organizer_profile": profile, "event_count": event_count})


@role_required(User.Role.ADMIN)
def organizers(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()[:100]
    profiles = OrganizerProfile.objects.select_related("user").annotate(event_count=Count("events", distinct=True))
    if query:
        profiles = profiles.filter(Q(organization_name__icontains=query) | Q(user__email__icontains=query))
    return render(request, "dashboard/organizers.html", {"organizers": profiles.order_by("organization_name"), "query": query})


@role_required(User.Role.ADMIN)
def events(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()[:100]
    status = request.GET.get("status", "")
    records = Event.objects.select_related("organizer__user", "reviewed_by").order_by("-created_at")
    if query:
        records = records.filter(Q(title__icontains=query) | Q(organizer__organization_name__icontains=query) | Q(organizer__user__email__icontains=query))
    if status in Event.Status.values:
        records = records.filter(status=status)
    else:
        status = ""
    page_obj = Paginator(records, 25).get_page(request.GET.get("page"))
    return render(request, "dashboard/events.html", {"page_obj": page_obj, "query": query, "selected_status": status, "statuses": Event.Status.choices})


@role_required(User.Role.ADMIN)
def event_review(request: HttpRequest, event_id: int) -> HttpResponse:
    event = get_object_or_404(Event.objects.select_related("organizer__user"), pk=event_id)
    form = EventReviewForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            event = get_object_or_404(Event.objects.select_for_update(), pk=event_id)
            if event.status != Event.Status.PENDING_REVIEW:
                form.add_error(None, "Only events awaiting review can be approved or rejected.")
            else:
                action = form.cleaned_data["action"]
                event.status = Event.Status.PUBLISHED if action == "approve" else Event.Status.REJECTED
                event.reviewed_by = request.user
                event.reviewed_at = timezone.now()
                event.rejection_reason = "" if action == "approve" else form.cleaned_data["rejection_reason"].strip()
                event.save(update_fields=["status", "reviewed_by", "reviewed_at", "rejection_reason", "updated_at"])
                audit(request, f"event.{action}d" if action == "approve" else "event.rejected", event,
                    f"Event {event.status.lower()}." + (f" Reason: {event.rejection_reason}" if event.rejection_reason else ""))
                messages.success(request, "Event approved and published." if action == "approve" else "Event rejected with feedback.")
                return redirect("dashboard:events")
    return render(request, "dashboard/event_review.html", {"event": event, "form": form})


@role_required(User.Role.ADMIN)
@require_POST
def event_status(request: HttpRequest, event_id: int) -> HttpResponse:
    event = get_object_or_404(Event, pk=event_id)
    form = EventStatusForm(request.POST)
    if not form.is_valid():
        messages.error(request, "Choose a valid status and provide a reason of at least 10 characters.")
        return redirect("dashboard:event_review", event_id=event.pk)
    with transaction.atomic():
        event = get_object_or_404(Event.objects.select_for_update(), pk=event_id)
        target = form.cleaned_data["status"]
        valid = (target == Event.Status.CANCELLED and event.status not in {Event.Status.CANCELLED, Event.Status.COMPLETED}) or (
            target == Event.Status.COMPLETED and event.status == Event.Status.PUBLISHED and event.end_time <= timezone.now())
        if not valid:
            messages.error(request, "That status transition is not allowed for this event.")
        else:
            previous = event.status
            event.status = target
            if target == Event.Status.CANCELLED:
                event.rejection_reason = ""
            event.save(update_fields=["status", "rejection_reason", "updated_at"])
            audit(request, "event.status_changed", event, f"{previous} -> {target}. Reason: {form.cleaned_data['reason']}")
            messages.success(request, f"Event status changed to {event.get_status_display()}.")
    return redirect("dashboard:event_review", event_id=event.pk)


@role_required(User.Role.ADMIN)
def activity_logs(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()[:100]
    records = ActivityLog.objects.select_related("user").order_by("-created_at")
    if query:
        records = records.filter(Q(action__icontains=query) | Q(entity_type__icontains=query) | Q(entity_id__icontains=query) | Q(description__icontains=query) | Q(user__email__icontains=query))
    page_obj = Paginator(records, 50).get_page(request.GET.get("page"))
    return render(request, "dashboard/activity_logs.html", {"page_obj": page_obj, "query": query})
