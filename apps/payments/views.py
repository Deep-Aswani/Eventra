import stripe
from django.conf import settings
from django.contrib import messages
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from apps.accounts.models import User
from apps.accounts.views import role_required
from apps.ticketing.models import Booking

from .services import PaymentUnavailable, create_checkout_session, process_webhook_event


@require_POST
@role_required(User.Role.ATTENDEE)
def checkout(request, booking_reference):
    booking = get_object_or_404(Booking, booking_reference=booking_reference, attendee=request.user)
    if not settings.STRIPE_SECRET_KEY:
        messages.error(request, "Online payment is not configured yet.")
        return redirect("ticketing:booking_detail", booking_reference=booking.booking_reference)
    stripe.api_key = settings.STRIPE_SECRET_KEY
    try:
        url = create_checkout_session(booking=booking, attendee=request.user, base_url=request.build_absolute_uri("/").rstrip("/"))
    except PaymentUnavailable as error:
        messages.error(request, str(error))
        return redirect("ticketing:booking_detail", booking_reference=booking.booking_reference)
    return redirect(url)


@role_required(User.Role.ATTENDEE)
def checkout_return(request, booking_reference, cancelled=False):
    booking = get_object_or_404(Booking, booking_reference=booking_reference, attendee=request.user)
    return render(request, "payments/checkout_return.html", {"booking": booking, "cancelled": cancelled})


@csrf_exempt
@require_POST
def stripe_webhook(request):
    if not settings.STRIPE_WEBHOOK_SECRET:
        return HttpResponseBadRequest("Webhook is not configured.")
    try:
        event = stripe.Webhook.construct_event(request.body, request.headers.get("Stripe-Signature", ""), settings.STRIPE_WEBHOOK_SECRET)
    except (ValueError, stripe.SignatureVerificationError):
        return HttpResponseBadRequest("Invalid webhook signature.")
    try:
        process_webhook_event(event)
    except Exception:
        return HttpResponse("Webhook processing failed; Stripe may retry.", status=500)
    return HttpResponse("Webhook received.", status=200)
