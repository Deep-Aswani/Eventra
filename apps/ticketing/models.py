import secrets
import uuid

from django.conf import settings
from django.db import models
from django.db.models import Q


def new_verification_token():
    return secrets.token_urlsafe(32)


class TicketCategory(models.Model):
    event = models.ForeignKey("events.Event", on_delete=models.PROTECT, related_name="ticket_categories")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity_available = models.PositiveIntegerField()
    sales_start = models.DateTimeField(null=True, blank=True, db_index=True)
    sales_end = models.DateTimeField(null=True, blank=True, db_index=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=["event", "is_active"], name="ticket_event_active_idx")]
        constraints = [
            models.CheckConstraint(condition=Q(price__gte=0), name="ticket_price_nonnegative"),
            models.CheckConstraint(condition=Q(sales_end__isnull=True) | Q(sales_start__isnull=True) | Q(sales_end__gt=models.F("sales_start")), name="ticket_sales_window_valid"),
        ]

    def __str__(self):
        return f"{self.event}: {self.name}"


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING_PAYMENT = "PENDING_PAYMENT", "Pending payment"
        CONFIRMED = "CONFIRMED", "Confirmed"
        FAILED = "FAILED", "Failed"
        EXPIRED = "EXPIRED", "Expired"
        CANCELLED = "CANCELLED", "Cancelled"

    booking_reference = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    submission_key = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, null=True, blank=True)
    attendee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="bookings")
    event = models.ForeignKey("events.Event", on_delete=models.PROTECT, related_name="bookings")
    ticket_category = models.ForeignKey(TicketCategory, on_delete=models.PROTECT, related_name="bookings")
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.PENDING_PAYMENT, db_index=True)
    hold_expires_at = models.DateTimeField(null=True, blank=True, db_index=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=["attendee", "created_at"], name="booking_user_created_idx")]
        constraints = [
            models.CheckConstraint(condition=Q(quantity__gt=0), name="booking_quantity_positive"),
            models.CheckConstraint(condition=Q(unit_price__gte=0) & Q(total_amount__gte=0), name="booking_amounts_nonnegative"),
            models.CheckConstraint(condition=Q(total_amount=models.F("unit_price") * models.F("quantity")), name="booking_total_matches_quantity"),
        ]

    def __str__(self):
        return str(self.booking_reference)


class Ticket(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        USED = "USED", "Used"
        VOID = "VOID", "Void"

    ticket_reference = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    verification_token = models.CharField(max_length=64, default=new_verification_token, unique=True, editable=False)
    booking = models.ForeignKey(Booking, on_delete=models.PROTECT, related_name="tickets")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE, db_index=True)
    qr_image = models.CharField(max_length=500, blank=True)
    issued_at = models.DateTimeField(auto_now_add=True)
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.ticket_reference)


class InventoryReservation(models.Model):
    """Temporary holds are separate records so booking history is retained."""
    booking = models.OneToOneField(Booking, on_delete=models.PROTECT, related_name="inventory_reservation")
    ticket_category = models.ForeignKey(TicketCategory, on_delete=models.PROTECT, related_name="reservations")
    quantity = models.PositiveIntegerField()
    expires_at = models.DateTimeField(db_index=True)
    released_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(quantity__gt=0), name="reservation_quantity_positive")]


class ActivityLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="activity_logs")
    action = models.CharField(max_length=100, db_index=True)
    entity_type = models.CharField(max_length=100, blank=True)
    entity_id = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        indexes = [models.Index(fields=["entity_type", "entity_id"], name="activity_entity_idx")]
