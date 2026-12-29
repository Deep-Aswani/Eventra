import uuid

from django import forms

from .models import TicketCategory


class TicketSelectionForm(forms.Form):
    ticket_category = forms.ModelChoiceField(queryset=TicketCategory.objects.none(), label="Ticket")
    quantity = forms.IntegerField(min_value=1, max_value=20, initial=1)
    submission_key = forms.UUIDField(widget=forms.HiddenInput, initial=uuid.uuid4)

    def __init__(self, *args, event, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["ticket_category"].queryset = event.ticket_categories.filter(is_active=True)
