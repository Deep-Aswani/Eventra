from django.conf import settings
from django.db import models
from django.db.models import Q
from django.core.validators import FileExtensionValidator


class Event(models.Model):
    class Category(models.TextChoices):
        TECHNICAL = "TECHNICAL", "Technical"
        CULTURAL = "CULTURAL", "Cultural"
        SPORTS = "SPORTS", "Sports"
        WORKSHOP = "WORKSHOP", "Workshop"
        SEMINAR = "SEMINAR", "Seminar"
        COMPETITION = "COMPETITION", "Competition"
        OTHER = "OTHER", "Other"

    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        PENDING_REVIEW = "PENDING_REVIEW", "Pending review"
        PUBLISHED = "PUBLISHED", "Published"
        REJECTED = "REJECTED", "Rejected"
        CANCELLED = "CANCELLED", "Cancelled"
        COMPLETED = "COMPLETED", "Completed"

    organizer = models.ForeignKey("organizers.OrganizerProfile", on_delete=models.PROTECT, related_name="events")
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, unique=True)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=Category.choices, db_index=True)
    banner_image = models.ImageField(
        upload_to="event_banners/%Y/%m/", max_length=500, blank=True,
        validators=[FileExtensionValidator(("jpg", "jpeg", "png", "webp"))],
    )
    venue = models.CharField(max_length=255)
    venue_address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    start_time = models.DateTimeField(db_index=True)
    end_time = models.DateTimeField()
    capacity = models.PositiveIntegerField()
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.DRAFT, db_index=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviewed_events")
    reviewed_at = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=["status", "start_time"], name="event_status_start_idx")]
        constraints = [
            models.CheckConstraint(condition=Q(end_time__gt=models.F("start_time")), name="event_end_after_start"),
            models.CheckConstraint(condition=Q(capacity__gt=0), name="event_capacity_positive"),
            models.CheckConstraint(condition=~Q(status="REJECTED") | ~Q(rejection_reason=""), name="rejected_event_has_reason"),
        ]

    def __str__(self):
        return self.title
