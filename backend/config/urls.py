"""Rotas do backend: API pública, schema OpenAPI, admin de gestão e saúde."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from apps.nucleo.views import saude

urlpatterns = [
    path("gestao/", admin.site.urls),
    path("saude/", saude, name="saude"),
    path("api/v1/", include(("config.api_urls", "api"))),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
]

if settings.API_DOCS_PUBLICOS:
    urlpatterns.append(
        path(
            "api/schema/docs/",
            SpectacularSwaggerView.as_view(url_name="schema"),
            name="schema-docs",
        )
    )

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
