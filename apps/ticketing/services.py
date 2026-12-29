from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.db.models import Sum
from django.utils import timezone

from apps.events.models import Event

from .models import Booking, InventoryReservation, Ticket, TicketCategory

HOLD_DURATION = timedelta(minutes=35)


class BookingUnavailable(Exception):
    pass


def ticket_inventory(category, now=None):
    now = now or timezone.now()
    sold = Booking.objects.filter(ticket_category=category, status=Booking.Status.CONFIRMED).aggregate(n=Sum("quantity"))["n"] or 0
    held = InventoryReservation.objects.filter(ticket_category=category, booking__status=Booking.Status.PENDING_PAYMENT,
        expires_at__gt=now, released_at__isnull=True).aggregate(n=Sum("quantity"))["n"] or 0
    sales_open = (category.sales_start is None or category.sales_start <= now) and (category.sales_end is None or category.sales_end >= now)
    return {"sold": sold, "reserved": held, "available": max(0, category.quantity_available - sold - held), "sales_open": sales_open}


def release_expired_reservations(now=None, *, category_id=None):
    now = now or timezone.now()
    due = InventoryReservation.objects.filter(released_at__isnull=True, expires_at__lte=now)
    if category_id is not None:
        due = due.filter(ticket_category_id=category_id)
    category_ids = due.values_list("ticket_category_id", flat=True).distinct().order_by("ticket_category_id")
    count = 0
    for category_id in category_ids:
        with transaction.atomic():
            TicketCategory.objects.select_for_update().filter(pk=category_id).first()
            due_reservations = InventoryReservation.objects.filter(
                ticket_category_id=category_id, released_at__isnull=True, expires_at__lte=now,
                booking__status=Booking.Status.PENDING_PAYMENT)
            booking_ids = list(due_reservations.values_list("booking_id", flat=True))
            list(Booking.objects.select_for_update().filter(pk__in=booking_ids))
            reservations = list(InventoryReservation.objects.select_for_update().filter(pk__in=due_reservations.values("pk")))
            if reservations:
                ids = [r.booking_id for r in reservations]
                InventoryReservation.objects.filter(pk__in=[r.pk for r in reservations]).update(released_at=now)
                count += Booking.objects.filter(pk__in=ids, status=Booking.Status.PENDING_PAYMENT).update(status=Booking.Status.EXPIRED, updated_at=now)
    return count


def create_booking(*, attendee, event_slug, category_id, quantity, submission_key):
    """Serialize an attendee's retries and inventory changes under database row locks."""
    User = get_user_model()
    try:
        with transaction.atomic():
            User.objects.select_for_update().get(pk=attendee.pk)
            prior = Booking.objects.filter(attendee=attendee, submission_key=submission_key).first()
            if prior:
                return prior
            event = Event.objects.select_for_update().get(slug=event_slug, status=Event.Status.PUBLISHED)
            category = TicketCategory.objects.select_for_update().get(pk=category_id, event=event, is_active=True)
            now = timezone.now()
            release_expired_reservations(now, category_id=category.pk)
            inventory = ticket_inventory(category, now)
            if event.end_time < now or not inventory["sales_open"]:
                raise BookingUnavailable("Ticket sales are closed for this event.")
            if quantity > inventory["available"]:
                raise BookingUnavailable("The requested quantity is no longer available.")
            amount = category.price * quantity
            if amount > Decimal("99999999.99"):
                raise BookingUnavailable("The booking total exceeds the supported amount.")
            free = amount == 0
            booking = Booking.objects.create(attendee=attendee, event=event, ticket_category=category,
                quantity=quantity, unit_price=category.price, total_amount=amount, submission_key=submission_key,
                status=Booking.Status.CONFIRMED if free else Booking.Status.PENDING_PAYMENT,
                confirmed_at=now if free else None, hold_expires_at=None if free else now + HOLD_DURATION)
            if free:
                Ticket.objects.bulk_create([Ticket(booking=booking) for _ in range(quantity)])
            else:
                InventoryReservation.objects.create(booking=booking, ticket_category=category, quantity=quantity, expires_at=booking.hold_expires_at)
            return booking
    except IntegrityError:
        prior = Booking.objects.filter(attendee=attendee, submission_key=submission_key).first()
        if prior:
            return prior
        raise
