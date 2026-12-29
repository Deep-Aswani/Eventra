from django import forms

from apps.accounts.models import User
from apps.events.models import Event
from apps.organizers.models import OrganizerProfile


class AdminUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["role", "is_active"]

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("role") == User.Role.ORGANIZER and self.instance.pk and not OrganizerProfile.objects.filter(user=self.instance).exists():
            self.add_error("role", "Create an organizer profile before assigning the organizer role.")
        return cleaned


class EventReviewForm(forms.Form):
    action = forms.ChoiceField(choices=[("approve", "Approve event"), ("reject", "Reject event")])
    rejection_reason = forms.CharField(required=False, max_length=2000, widget=forms.Textarea(attrs={"rows": 4}))

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("action") == "reject" and len((cleaned.get("rejection_reason") or "").strip()) < 10:
            self.add_error("rejection_reason", "Enter a review reason of at least 10 characters.")
        return cleaned


class EventStatusForm(forms.Form):
    status = forms.ChoiceField(choices=[(Event.Status.CANCELLED, "Cancelled"), (Event.Status.COMPLETED, "Completed")])
    reason = forms.CharField(max_length=500, widget=forms.Textarea(attrs={"rows": 3}))

    def clean_reason(self):
        reason = self.cleaned_data["reason"].strip()
        if len(reason) < 10:
            raise forms.ValidationError("Enter a reason of at least 10 characters.")
        return reason
