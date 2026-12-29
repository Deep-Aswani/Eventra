from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.accounts.models import User
from apps.accounts.views import role_required
from apps.attendance.services import qr_data_url
from apps.events.models import Event

from .forms import TicketSelectionForm
from .models import Booking, Ticket
from .services import BookingUnavailable, create_booking, release_expired_reservations


@require_POST
@role_required(User.Role.ATTENDEE)
def book_event(request, slug):
    event = get_object_or_404(Event, slug=slug, status=Event.Status.PUBLISHED)
    form = TicketSelectionForm(request.POST, event=event)
    if form.is_valid():
        try:
            booking = create_booking(attendee=request.user, event_slug=slug,
                category_id=form.cleaned_data["ticket_category"].pk, quantity=form.cleaned_data["quantity"],
                submission_key=form.cleaned_data["submission_key"])
        except BookingUnavailable as error:
            form.add_error(None, str(error))
        else:
            return redirect("ticketing:booking_detail", booking_reference=booking.booking_reference)
    from apps.events.views import event_detail
    return event_detail(request, slug, booking_form=form)


@role_required(User.Role.ATTENDEE)
def booking_history(request):
    release_expired_reservations()
    bookings = Booking.objects.filter(attendee=request.user).select_related("event", "ticket_category").order_by("-created_at")
    page_obj = Paginator(bookings, 15).get_page(request.GET.get("page"))
    return render(request, "ticketing/booking_history.html", {"page_obj": page_obj})


@role_required(User.Role.ATTENDEE)
def booking_detail(request, booking_reference):
    release_expired_reservations()
    booking = get_object_or_404(Booking.objects.select_related("event", "ticket_category"), booking_reference=booking_reference, attendee=request.user)
    tickets = list(booking.tickets.all()) if booking.status == Booking.Status.CONFIRMED else []
    for ticket in tickets:
        ticket.qr_data_url = qr_data_url(ticket.verification_token)
    return render(request, "ticketing/booking_detail.html", {"booking": booking, "tickets": tickets, "latest_payment": booking.payments.order_by("-created_at").first()})


@role_required(User.Role.ATTENDEE)
def my_tickets(request):
    release_expired_reservations()
    tickets = Ticket.objects.filter(booking__attendee=request.user, booking__status=Booking.Status.CONFIRMED).select_related("booking__event", "booking__ticket_category").order_by("-issued_at")
    tickets = list(tickets)
    for ticket in tickets:
        ticket.qr_data_url = qr_data_url(ticket.verification_token)
    return render(request, "ticketing/my_tickets.html", {"tickets": tickets})


@role_required(User.Role.ATTENDEE)
def ticket_detail(request, ticket_reference):
    ticket = get_object_or_404(Ticket.objects.select_related("booking__event", "booking__ticket_category"),
        ticket_reference=ticket_reference, booking__attendee=request.user, booking__status=Booking.Status.CONFIRMED)
    ticket.qr_data_url = qr_data_url(ticket.verification_token)
    return render(request, "ticketing/ticket_detail.html", {"ticket": ticket})
