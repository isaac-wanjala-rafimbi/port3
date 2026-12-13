from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from content.views import home, first_login

urlpatterns = [
    path('admin/login/', first_login, name='first_login'),
    path('admin/', admin.site.urls),
    path('', home),
    path('portfolio.css', serve, {'document_root': settings.BASE_DIR, 'path':'portfolio.css'}),
    path('manrope.woff2', serve, {'document_root': settings.BASE_DIR, 'path':'manrope.woff2'}),
] + static('/images/', document_root=settings.BASE_DIR/'images') + static('/uploads/', document_root=settings.MEDIA_ROOT)
