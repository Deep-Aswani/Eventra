from django import forms
from django.db.models import Sum
from django.utils import timezone

from apps.events.models import Event
from apps.ticketing.models import Booking, InventoryReservation, TicketCategory


class EventForm(forms.ModelForm):
    capacity = forms.IntegerField(min_value=1, widget=forms.NumberInput(attrs={"min": 1}))
    start_time = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
    )
    end_time = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
    )

    class Meta:
        model = Event
        fields = (
            "title", "description", "category", "banner_image", "venue", "venue_address",
            "city", "start_time", "end_time", "capacity",
        )
        widgets = {
            "description": forms.Textarea(attrs={"rows": 6}),
            "venue_address": forms.Textarea(attrs={"rows": 3}),
            "start_time": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "end_time": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "capacity": forms.NumberInput(attrs={"min": 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"
        self.fields["banner_image"].widget.attrs.update({"data-image-preview-input": "true", "accept": "image/*"})
        self.fields["banner_image"].help_text = "PNG, JPEG or WebP. Maximum file size 5 MB."

    def clean_banner_image(self):
        image = self.cleaned_data.get("banner_image")
        if image and not getattr(image, "_committed", False) and image.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Choose an image smaller than 5 MB.")
        return image

    def clean(self):
        data = super().clean()
        start = data.get("start_time")
        end = data.get("end_time")
        capacity = data.get("capacity")
        if start and end and end <= start:
            self.add_error("end_time", "The end time must be later than the start time.")
        if capacity is not None and self.instance.pk:
            confirmed = Booking.objects.filter(
                event=self.instance, status=Booking.Status.CONFIRMED
            ).aggregate(total=Sum("quantity"))["total"] or 0
            reserved = InventoryReservation.objects.filter(
                ticket_category__event=self.instance,
                booking__status=Booking.Status.PENDING_PAYMENT,
                expires_at__gt=timezone.now(), released_at__isnull=True,
            ).aggregate(total=Sum("quantity"))["total"] or 0
            allocated = TicketCategory.objects.filter(event=self.instance).aggregate(
                total=Sum("quantity_available")
            )["total"] or 0
            minimum = max(confirmed + reserved, allocated)
            if capacity < minimum:
                self.add_error("capacity", f"Capacity cannot be below {minimum} tickets already sold, held or allocated.")
        return data


class TicketCategoryForm(forms.ModelForm):
    sales_start = forms.DateTimeField(
        required=False, input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
    )
    sales_end = forms.DateTimeField(
        required=False, input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%dT%H:%M:%S"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
    )

    class Meta:
        model = TicketCategory
        fields = ("name", "description", "price", "quantity_available", "sales_start", "sales_end", "is_active")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "price": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
            "quantity_available": forms.NumberInput(attrs={"min": 0}),
            "sales_start": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "sales_end": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
        }

    def __init__(self, *args, event, **kwargs):
        self.event = event
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

    def clean_quantity_available(self):
        quantity = self.cleaned_data["quantity_available"]
        category = self.instance
        confirmed = 0
        reserved = 0
        if category.pk:
            confirmed = Booking.objects.filter(
                ticket_category=category, status=Booking.Status.CONFIRMED
            ).aggregate(total=Sum("quantity"))["total"] or 0
            reserved = InventoryReservation.objects.filter(
                ticket_category=category, booking__status=Booking.Status.PENDING_PAYMENT,
                expires_at__gt=timezone.now(), released_at__isnull=True,
            ).aggregate(total=Sum("quantity"))["total"] or 0
        if quantity < confirmed + reserved:
            raise forms.ValidationError(f"Quantity cannot be below {confirmed + reserved} tickets already sold or held.")
        other_allocated = TicketCategory.objects.filter(event=self.event).exclude(pk=category.pk).aggregate(
            total=Sum("quantity_available")
        )["total"] or 0
        if quantity + other_allocated > self.event.capacity:
            raise forms.ValidationError(f"All ticket category quantities together cannot exceed event capacity ({self.event.capacity}).")
        return quantity

    def clean(self):
        data = super().clean()
        start, end = data.get("sales_start"), data.get("sales_end")
        if start and end and end <= start:
            self.add_error("sales_end", "Sales must end after they start.")
        return data
