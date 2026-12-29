import uuid
from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.db.models import Sum
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.template.defaultfilters import slugify
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.accounts.models import User
from apps.accounts.views import role_required
from apps.attendance.models import AttendanceRecord
from apps.events.models import Event
from apps.organizers.forms import EventForm, TicketCategoryForm
from apps.organizers.models import OrganizerProfile
from apps.payments.models import Payment
from apps.ticketing.models import Booking, InventoryReservation, TicketCategory


def organizer_profile_for(user):
    return get_object_or_404(OrganizerProfile, user=user)


def owned_event(user, event_id):
    return get_object_or_404(Event, pk=event_id, organizer__user=user)


def event_summary(event):
    confirmed = Booking.objects.filter(event=event, status=Booking.Status.CONFIRMED)
    return {
        "confirmed_bookings": confirmed.count(),
        "tickets_sold": confirmed.aggregate(total=Sum("quantity"))["total"] or 0,
        "gross_sales": Payment.objects.filter(
            booking__event=event, booking__status=Booking.Status.CONFIRMED, status=Payment.Status.SUCCEEDED
        ).aggregate(total=Sum("amount"))["total"] or Decimal("0.00"),
        "attendance_count": AttendanceRecord.objects.filter(event=event).count(),
    }


def attach_summaries(events):
    for event in events:
        event.summary = event_summary(event)
    return events


@role_required(User.Role.ORGANIZER)
def dashboard(request: HttpRequest) -> HttpResponse:
    profile = organizer_profile_for(request.user)
    events = attach_summaries(list(Event.objects.filter(organizer=profile).order_by("-created_at")))
    totals = {
        "events": len(events),
        "published": sum(event.status == Event.Status.PUBLISHED for event in events),
        "tickets_sold": sum(event.summary["tickets_sold"] for event in events),
        "gross_sales": sum((event.summary["gross_sales"] for event in events), Decimal("0.00")),
        "attendance": sum(event.summary["attendance_count"] for event in events),
    }
    return render(request, "organizers/dashboard.html", {"profile": profile, "events": events, "totals": totals})


@role_required(User.Role.ORGANIZER)
def event_list(request: HttpRequest) -> HttpResponse:
    profile = organizer_profile_for(request.user)
    events = attach_summaries(list(Event.objects.filter(organizer=profile).order_by("-created_at")))
    return render(request, "organizers/event_list.html", {"events": events})


def assign_unique_slug(title):
    return f"{slugify(title)[:240] or 'event'}-{uuid.uuid4().hex[:12]}"


@role_required(User.Role.ORGANIZER)
def event_create(request: HttpRequest) -> HttpResponse:
    profile = organizer_profile_for(request.user)
    form = EventForm(
        request.POST if request.method == "POST" else None,
        request.FILES if request.method == "POST" else None,
    )
    if request.method == "POST" and form.is_valid():
        event = form.save(commit=False)
        event.organizer = profile
        event.slug = assign_unique_slug(event.title)
        event.status = Event.Status.PENDING_REVIEW if "submit_for_review" in request.POST else Event.Status.DRAFT
        event.save()
        messages.success(request, "Event submitted for review." if event.status == Event.Status.PENDING_REVIEW else "Draft event created.")
        return redirect("organizers:event_detail", event_id=event.pk)
    return render(request, "organizers/event_form.html", {"form": form, "is_create": True})


@role_required(User.Role.ORGANIZER)
def event_detail(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    summary = event_summary(event)
    categories = list(event.ticket_categories.order_by("created_at"))
    now = timezone.now()
    for category in categories:
        category.sold = Booking.objects.filter(
            ticket_category=category, status=Booking.Status.CONFIRMED
        ).aggregate(total=Sum("quantity"))["total"] or 0
        category.reserved = InventoryReservation.objects.filter(
            ticket_category=category, booking__status=Booking.Status.PENDING_PAYMENT,
            expires_at__gt=now, released_at__isnull=True,
        ).aggregate(total=Sum("quantity"))["total"] or 0
        category.remaining = max(0, category.quantity_available - category.sold - category.reserved)
    return render(request, "organizers/event_detail.html", {
        "event": event, "summary": summary, "categories": categories,
    })


@role_required(User.Role.ORGANIZER)
def event_edit(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    if event.status in {Event.Status.CANCELLED, Event.Status.COMPLETED}:
        return render(request, "403.html", status=403)
    form = EventForm(instance=event)
    if request.method == "POST":
        with transaction.atomic():
            event = get_object_or_404(
                Event.objects.select_for_update(), pk=event_id, organizer__user=request.user
            )
            form = EventForm(request.POST, request.FILES, instance=event)
            if form.is_valid():
                event = form.save(commit=False)
                was_published = event.status == Event.Status.PUBLISHED
                if was_published:
                    event.status = Event.Status.PENDING_REVIEW
                    event.reviewed_by = None
                    event.reviewed_at = None
                    event.rejection_reason = ""
                event.save()
                messages.success(request, "Changes saved and sent for review." if was_published else "Event changes saved.")
                return redirect("organizers:event_detail", event_id=event.pk)
    return render(request, "organizers/event_form.html", {"form": form, "event": event, "is_create": False})


@role_required(User.Role.ORGANIZER)
@require_POST
def submit_event(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    if event.status not in {Event.Status.DRAFT, Event.Status.REJECTED}:
        messages.info(request, "Only a draft or rejected event can be submitted for review.")
    else:
        event.status = Event.Status.PENDING_REVIEW
        event.reviewed_by = None
        event.reviewed_at = None
        event.rejection_reason = ""
        event.save(update_fields=["status", "reviewed_by", "reviewed_at", "rejection_reason", "updated_at"])
        messages.success(request, "Event submitted for administrator review.")
    return redirect("organizers:event_detail", event_id=event.pk)


@role_required(User.Role.ORGANIZER)
def ticket_categories(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    if event.status in {Event.Status.CANCELLED, Event.Status.COMPLETED}:
        return render(request, "403.html", status=403)
    form = TicketCategoryForm(request.POST if request.method == "POST" else None, event=event)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            locked_event = get_object_or_404(
                Event.objects.select_for_update(), pk=event.pk, organizer__user=request.user
            )
            form = TicketCategoryForm(request.POST, event=locked_event)
            if form.is_valid():
                category = form.save(commit=False)
                category.event = locked_event
                category.save()
                messages.success(request, "Ticket category created.")
                return redirect("organizers:ticket_categories", event_id=event.pk)
        messages.error(request, "Ticket inventory changed while saving. Review the quantities and try again.")
    return render(request, "organizers/ticket_categories.html", {
        "event": event, "categories": event.ticket_categories.order_by("name"), "form": form,
    })


@role_required(User.Role.ORGANIZER)
def ticket_category_edit(request: HttpRequest, event_id: int, category_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    category = get_object_or_404(TicketCategory, pk=category_id, event=event)
    form = TicketCategoryForm(
        request.POST if request.method == "POST" else None, instance=category, event=event
    )
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            locked_event = get_object_or_404(
                Event.objects.select_for_update(), pk=event.pk, organizer__user=request.user
            )
            category = get_object_or_404(TicketCategory, pk=category.pk, event=locked_event)
            form = TicketCategoryForm(request.POST, instance=category, event=locked_event)
            if form.is_valid():
                form.save()
                messages.success(request, "Ticket category updated.")
                return redirect("organizers:ticket_categories", event_id=event.pk)
        messages.error(request, "Ticket inventory changed while saving. Review the quantities and try again.")
    return render(request, "organizers/ticket_category_form.html", {"event": event, "form": form, "category": category})


@role_required(User.Role.ORGANIZER)
@require_POST
def ticket_category_deactivate(request: HttpRequest, event_id: int, category_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    category = get_object_or_404(TicketCategory, pk=category_id, event=event)
    category.is_active = False
    category.save(update_fields=["is_active", "updated_at"])
    messages.success(request, "Ticket category deactivated. Existing bookings are preserved.")
    return redirect("organizers:ticket_categories", event_id=event.pk)


@role_required(User.Role.ORGANIZER)
def registrations(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    bookings = event.bookings.select_related("attendee", "ticket_category").order_by("-created_at")
    return render(request, "organizers/registrations.html", {
        "event": event, "bookings": bookings, "summary": event_summary(event),
    })


@role_required(User.Role.ORGANIZER)
def sales(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    categories = list(event.ticket_categories.order_by("name"))
    now = timezone.now()
    for category in categories:
        category.sold = Booking.objects.filter(
            ticket_category=category, status=Booking.Status.CONFIRMED
        ).aggregate(total=Sum("quantity"))["total"] or 0
        category.revenue = Payment.objects.filter(
            booking__ticket_category=category, booking__status=Booking.Status.CONFIRMED,
            status=Payment.Status.SUCCEEDED
        ).aggregate(total=Sum("amount"))["total"] or Decimal("0.00")
        category.reserved = InventoryReservation.objects.filter(
            ticket_category=category, booking__status=Booking.Status.PENDING_PAYMENT,
            expires_at__gt=now, released_at__isnull=True,
        ).aggregate(total=Sum("quantity"))["total"] or 0
        category.remaining = max(0, category.quantity_available - category.sold - category.reserved)
    return render(request, "organizers/sales.html", {
        "event": event, "categories": categories, "summary": event_summary(event),
    })


@role_required(User.Role.ORGANIZER)
def attendance(request: HttpRequest, event_id: int) -> HttpResponse:
    event = owned_event(request.user, event_id)
    records = AttendanceRecord.objects.filter(event=event).select_related(
        "checked_in_by", "ticket__booking__attendee", "ticket__booking__ticket_category"
    ).order_by("-checked_in_at")
    summary = event_summary(event)
    return render(request, "organizers/attendance.html", {
        "event": event, "records": records, "summary": summary,
    })
