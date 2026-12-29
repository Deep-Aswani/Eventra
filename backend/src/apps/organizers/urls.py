from django.urls import path

from . import views

app_name = "organizers"

urlpatterns = [
    path("events/", views.event_list, name="event_list"),
    path("events/create/", views.event_create, name="event_create"),
    path("events/<int:event_id>/", views.event_detail, name="event_detail"),
    path("events/<int:event_id>/edit/", views.event_edit, name="event_edit"),
    path("events/<int:event_id>/submit/", views.submit_event, name="submit_event"),
    path("events/<int:event_id>/tickets/", views.ticket_categories, name="ticket_categories"),
    path("events/<int:event_id>/tickets/<int:category_id>/edit/", views.ticket_category_edit, name="ticket_category_edit"),
    path("events/<int:event_id>/tickets/<int:category_id>/deactivate/", views.ticket_category_deactivate, name="ticket_category_deactivate"),
    path("events/<int:event_id>/registrations/", views.registrations, name="registrations"),
    path("events/<int:event_id>/sales/", views.sales, name="sales"),
    path("events/<int:event_id>/attendance/", views.attendance, name="attendance"),
]
