import base64
from io import BytesIO
from uuid import UUID

from django.db import IntegrityError, transaction

from apps.ticketing.models import Booking, Ticket

from .models import AttendanceRecord


def qr_data_url(value):
    import qrcode

    image = qrcode.make(value)
    output = BytesIO()
    image.save(output, format="PNG")
    return "data:image/png;base64," + base64.b64encode(output.getvalue()).decode("ascii")


def _ticket_for_identifier(identifier):
    ticket = Ticket.objects.filter(verification_token=identifier).first()
    if ticket:
        return ticket
    try:
        ticket_id = UUID(identifier)
    except (ValueError, TypeError, AttributeError):
        return None
    return Ticket.objects.filter(ticket_reference=ticket_id).first()


def check_in_ticket(*, event, identifier, user, method):
    candidate = _ticket_for_identifier(identifier)
    if not candidate:
        return {"ok": False, "code": "INVALID", "message": "Ticket code not recognized."}
    try:
        with transaction.atomic():
            ticket = Ticket.objects.select_for_update().select_related("booking__event").get(pk=candidate.pk)
            if ticket.booking.event_id != event.pk:
                return {"ok": False, "code": "WRONG_EVENT", "message": "This ticket belongs to a different event."}
            if ticket.booking.event.status == ticket.booking.event.Status.CANCELLED or ticket.status == Ticket.Status.VOID:
                return {"ok": False, "code": "INVALID", "message": "This ticket or event is no longer valid."}
            if ticket.booking.status in {Booking.Status.CANCELLED, Booking.Status.FAILED, Booking.Status.EXPIRED}:
                return {"ok": False, "code": "INVALID", "message": "This booking is cancelled or no longer valid."}
            if ticket.booking.status != Booking.Status.CONFIRMED:
                return {"ok": False, "code": "UNCONFIRMED", "message": "This booking is not confirmed."}
            if ticket.status == Ticket.Status.USED or AttendanceRecord.objects.filter(ticket=ticket).exists():
                return {"ok": False, "code": "ALREADY_USED", "message": "This ticket has already been checked in."}
            if ticket.status != Ticket.Status.ACTIVE:
                return {"ok": False, "code": "INVALID", "message": "This ticket is no longer valid."}
            record = AttendanceRecord.objects.create(ticket=ticket, event=event, checked_in_by=user, method=method)
            ticket.status = Ticket.Status.USED
            ticket.used_at = record.checked_in_at
            ticket.save(update_fields=["status", "used_at"])
            return {"ok": True, "code": "SUCCESS", "message": "Ticket verified. Check-in recorded.", "record": record}
    except IntegrityError:
        return {"ok": False, "code": "ALREADY_USED", "message": "This ticket has already been checked in."}
