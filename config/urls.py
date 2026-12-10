from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include(("core.urls", "core"), namespace="core")),
    path("sermons/", include(("sermons.urls", "sermons"), namespace="sermons")),
    path("events/", include(("events.urls", "events"), namespace="events")),
    path("giving/", include(("giving.urls", "giving"), namespace="giving")),
    path("accounts/", include(("accounts.urls", "accounts"), namespace="accounts")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)