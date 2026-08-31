"""
core loyihasining bosh URL konfiguratsiyasi.
Sayt to'liq server tomonidan render qilinadigan Django shablonlari
(templates) yordamida ishlaydi.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, re_path, include
from django.templatetags.static import static as static_url
from django.views.generic import RedirectView
from django.views.static import serve as media_serve

from .views import HomeView, ContactView

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", HomeView.as_view(), name="home"),
    path("aloqa/", ContactView.as_view(), name="contact"),
    path("loyihalar/", include(("projects.urls", "projects"), namespace="projects")),
    path("blog/", include(("blog.urls", "blog"), namespace="blog")),
    path("favicon.ico", RedirectView.as_view(url=static_url("images/logo.png"), permanent=True)),

    # Yuklangan media fayllar (admin paneldagi rasmlar) — DEBUG=False'da ham ishlaydi.
    # Statik fayllarni WhiteNoise uzatadi.
    re_path(r"^media/(?P<path>.*)$", media_serve, {"document_root": settings.MEDIA_ROOT}),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
