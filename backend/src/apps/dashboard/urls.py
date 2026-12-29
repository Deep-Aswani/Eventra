from django.urls import path

from . import views

app_name = "dashboard"
urlpatterns = [
    path("dashboard/", views.dashboard, name="home"),
    path("users/", views.users, name="users"),
    path("users/<int:user_id>/", views.user_detail, name="user_detail"),
    path("organizers/", views.organizers, name="organizers"),
    path("events/", views.events, name="events"),
    path("events/<int:event_id>/review/", views.event_review, name="event_review"),
    path("events/<int:event_id>/status/", views.event_status, name="event_status"),
    path("activity-logs/", views.activity_logs, name="activity_logs"),
]
