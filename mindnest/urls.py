from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from usersapp.views import StrongPasswordChangeView

urlpatterns = [
    # ==========================
    # Users App (Main App)
    # ==========================
    path("", include("usersapp.urls")),

    # ==========================
    # Django Admin Panel
    # ==========================
    path("admin/", admin.site.urls),

    # ==========================
    # Password Change
    # ==========================
    path(
        "password/change/",
        StrongPasswordChangeView.as_view(
            template_name="usersapp/password_change.html"
        ),
        name="password_change",
    ),
    path(
        "password/change/done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="usersapp/password_change_done.html"
        ),
        name="password_change_done",
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
