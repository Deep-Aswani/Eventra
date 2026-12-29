from django.urls import path

from . import views

app_name = "attendance"
urlpatterns = [
    path("organizer/events/<int:event_id>/scanner/", views.scanner, name="scanner"),
    path("organizer/events/<int:event_id>/scanner/verify/", views.verify, name="verify"),
    path("organizer/events/<int:event_id>/scanner/manual/", views.manual_lookup, name="manual_lookup"),
]
