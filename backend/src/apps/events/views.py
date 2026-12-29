from datetime import datetime, time, timedelta

from django.core.paginator import Paginator
from django.db.models import OuterRef, Q, Subquery
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from apps.ticketing.models import TicketCategory
from apps.ticketing.services import ticket_inventory
from apps.ticketing.forms import TicketSelectionForm

from .models import Event


def published_events():
    starting_price = TicketCategory.objects.filter(
        event_id=OuterRef("pk"), is_active=True
    ).order_by("price").values("price")[:1]
    return Event.objects.filter(status=Event.Status.PUBLISHED).select_related("organizer").annotate(
        starting_price=Subquery(starting_price)
    )


def home(request: HttpRequest) -> HttpResponse:
    events = list(published_events().filter(end_time__gte=timezone.now()).order_by("start_time")[:7])
    return render(request, "home.html", {
        "featured_event": events[0] if events else None,
        "upcoming_events": events[1:],
    })


def event_list(request: HttpRequest) -> HttpResponse:
    query = request.GET.get("q", "").strip()[:100]
    category = request.GET.get("category", "")
    date_filter = request.GET.get("date", "")
    date_filters = (("today", "Today"), ("tomorrow", "Tomorrow"), ("weekend", "This Weekend"))
    events = published_events().filter(end_time__gte=timezone.now())
    if query:
        events = events.filter(
            Q(title__icontains=query) | Q(description__icontains=query) | Q(category__icontains=query) |
            Q(venue__icontains=query) | Q(venue_address__icontains=query) |
            Q(city__icontains=query) | Q(organizer__organization_name__icontains=query)
        )
    categories = dict(Event.Category.choices)
    if category in categories:
        events = events.filter(category=category)
    else:
        category = ""
    today = timezone.localdate()
    tomorrow = today + timedelta(days=1)
    day_after_tomorrow = tomorrow + timedelta(days=1)
    today_start = timezone.make_aware(datetime.combine(today, time.min))
    if date_filter == "today":
        events = events.filter(
            start_time__gte=today_start,
            start_time__lt=timezone.make_aware(datetime.combine(tomorrow, time.min)),
        )
    elif date_filter == "tomorrow":
        events = events.filter(
            start_time__gte=timezone.make_aware(datetime.combine(tomorrow, time.min)),
            start_time__lt=timezone.make_aware(datetime.combine(day_after_tomorrow, time.min)),
        )
    elif date_filter == "weekend":
        weekday = today.weekday()
        weekend_start_date = today if weekday == 5 else today - timedelta(days=1) if weekday == 6 else today + timedelta(days=5 - weekday)
        weekend_end_date = weekend_start_date + timedelta(days=2)
        events = events.filter(
            start_time__gte=timezone.make_aware(datetime.combine(weekend_start_date, time.min)),
            start_time__lt=timezone.make_aware(datetime.combine(weekend_end_date, time.min)),
        )
    else:
        date_filter = ""
    date_label = dict(date_filters).get(date_filter, "")
    page_obj = Paginator(events.order_by("start_time"), 12).get_page(request.GET.get("page"))
    return render(request, "events/event_list.html", {
        "page_obj": page_obj,
        "query": query,
        "selected_category": category,
        "categories": Event.Category.choices,
        "date_filter": date_filter,
        "date_filters": date_filters,
        "date_label": date_label,
        "result_count": page_obj.paginator.count,
    })


def event_detail(request: HttpRequest, slug: str, booking_form=None) -> HttpResponse:
    event = get_object_or_404(published_events(), slug=slug)
    categories = event.ticket_categories.filter(is_active=True).order_by("price", "name")
    now = timezone.now()
    for ticket_category in categories:
        for key, value in ticket_inventory(ticket_category, now).items():
            setattr(ticket_category, key, value)
    return render(request, "events/event_detail.html", {
        "event": event,
        "ticket_categories": categories,
        "now": now,
        "booking_form": booking_form or (TicketSelectionForm(event=event) if request.user.is_authenticated else None),
    })
