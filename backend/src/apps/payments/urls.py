from django.urls import path

from . import views

app_name = "payments"
urlpatterns = [
    path("payments/checkout/<uuid:booking_reference>/", views.checkout, name="checkout"),
    path("payments/success/<uuid:booking_reference>/", views.checkout_return, name="success"),
    path("payments/cancel/<uuid:booking_reference>/", views.checkout_return, {"cancelled": True}, name="cancel"),
    path("payments/stripe/webhook/", views.stripe_webhook, name="stripe_webhook"),
]
