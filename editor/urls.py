from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.views import PasswordResetConfirmView
from django.urls import path
from django.views.decorators.cache import never_cache
from django.views.static import serve
from content.views import home, first_login, photo

urlpatterns = []
if settings.ONLINE:
    urlpatterns += [
        path("activate/<uidb64>/<token>/", PasswordResetConfirmView.as_view(
            success_url="/admin/", post_reset_login=True,
        ), name="activate"),
        path("uploads/<path:name>", photo),
    ]
else:
    urlpatterns += [
        path("admin/login/", first_login, name="first_login"),
    ] + static("/uploads/", document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path("admin/", admin.site.urls),
    path("", never_cache(home)),
]
for asset in ("portfolio.css", "manrope.woff2", "images/isaac.jpeg",
              "images/Screenshot_1121.png", "images/Screenshot_1123.png",
              "images/Screenshot_1125.png"):
    urlpatterns.append(path(asset, serve, {"document_root": settings.BASE_DIR, "path": asset}))
