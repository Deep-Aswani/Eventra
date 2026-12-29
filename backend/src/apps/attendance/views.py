import json
from uuid import UUID

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET, require_POST

from apps.accounts.models import User
from apps.accounts.views import role_required
from apps.events.models import Event
from apps.ticketing.models import Booking, Ticket

from .models import AttendanceRecord
from .services import check_in_ticket


def owned_event(request, event_id):
    return get_object_or_404(Event, pk=event_id, organizer__user=request.user)


@role_required(User.Role.ORGANIZER)
@require_GET
def scanner(request, event_id):
    event = owned_event(request, event_id)
    return render(request, "attendance/scanner.html", {"event": event})


@role_required(User.Role.ORGANIZER)
@require_POST
def verify(request, event_id):
    event = owned_event(request, event_id)
    try:
        payload = json.loads(request.body or b"{}")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"ok": False, "code": "INVALID", "message": "Invalid request."}, status=400)
    if not isinstance(payload, dict) or not isinstance(payload.get("code"), str):
        return JsonResponse({"ok": False, "code": "INVALID", "message": "Ticket code is required."}, status=400)
    identifier = payload["code"].strip()[:128]
    result = check_in_ticket(event=event, identifier=identifier, user=request.user, method=AttendanceRecord.Method.QR)
    result.pop("record", None)
    return JsonResponse(result)


@role_required(User.Role.ORGANIZER)
def manual_lookup(request, event_id):
    event = owned_event(request, event_id)
    query = ""
    result = None
    booking = None
    if request.method == "POST":
        query = request.POST.get("identifier", "").strip()[:128]
        ticket = Ticket.objects.filter(ticket_reference=query).first()
        if ticket:
            result = check_in_ticket(event=event, identifier=query, user=request.user, method=AttendanceRecord.Method.MANUAL)
        else:
            try:
                reference = UUID(query)
            except (ValueError, TypeError, AttributeError):
                reference = None
            if reference:
                booking = Booking.objects.filter(booking_reference=reference, event=event).prefetch_related("tickets").first()
            if booking is None:
                elsewhere = Booking.objects.filter(booking_reference=reference).exists() if reference else False
                result = {"ok": False, "code": "WRONG_EVENT" if elsewhere else "INVALID", "message": "This booking belongs to a different event." if elsewhere else "No ticket or booking matched that reference."}
            elif booking.status != Booking.Status.CONFIRMED:
                result = {"ok": False, "code": "UNCONFIRMED", "message": "This booking is not confirmed."}
    return render(request, "attendance/manual_lookup.html", {
        "event": event, "query": query, "result": result, "booking": booking,
        "booking_tickets": booking.tickets.all() if booking else [],
    })
