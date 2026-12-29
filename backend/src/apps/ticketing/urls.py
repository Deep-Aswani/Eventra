from django.urls import path

from . import views

app_name = "ticketing"
urlpatterns = [
    path("events/<slug:slug>/book/", views.book_event, name="book_event"),
    path("my-bookings/", views.booking_history, name="booking_history"),
    path("my-bookings/<uuid:booking_reference>/", views.booking_detail, name="booking_detail"),
    path("my-tickets/", views.my_tickets, name="my_tickets"),
    path("my-tickets/<uuid:ticket_reference>/", views.ticket_detail, name="ticket_detail"),
]
