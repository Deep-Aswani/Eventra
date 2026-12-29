from django.conf import settings
from django.db import models


class AttendanceRecord(models.Model):
    class Method(models.TextChoices):
        QR = "QR", "QR"
        MANUAL = "MANUAL", "Manual"

    ticket = models.OneToOneField("ticketing.Ticket", on_delete=models.PROTECT, related_name="attendance")
    event = models.ForeignKey("events.Event", on_delete=models.PROTECT, related_name="attendance_records")
    checked_in_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="check_ins")
    checked_in_at = models.DateTimeField(auto_now_add=True, db_index=True)
    method = models.CharField(max_length=20, choices=Method.choices)

    class Meta:
        indexes = [models.Index(fields=["event", "checked_in_at"], name="attendance_event_time_idx")]
