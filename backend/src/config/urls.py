"""Root URL configuration for Eventra."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("", include("apps.accounts.urls")),
    path("organizer/", include("apps.organizers.urls")),
    path("admin/", include("apps.dashboard.urls")),
    path("admin/", admin.site.urls),
    path("", include("apps.payments.urls")),
    path("", include("apps.attendance.urls")),
    path("", include("apps.ticketing.urls")),
    path("", include("apps.events.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
