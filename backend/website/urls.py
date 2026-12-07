
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView
)

from .views import (
    ProfilView,
    PengurusViewSet,
    LayananViewSet,
    BeritaViewSet,
    AgendaViewSet,
    PesanViewSet,
    TautanViewSet,
    StaffTokenView,
    KelolaBeritaViewSet,
    KelolaPesanViewSet,
)

router = DefaultRouter()

router.register("pengurus", PengurusViewSet)
router.register("layanan", LayananViewSet)
router.register("berita", BeritaViewSet)
router.register("agenda", AgendaViewSet)
router.register("pesan", PesanViewSet)
router.register("tautan", TautanViewSet)

router.register(
    "kelola/berita",
    KelolaBeritaViewSet,
    basename="kelola-berita"
)

router.register(
    "kelola/pesan",
    KelolaPesanViewSet,
    basename="kelola-pesan"
)

urlpatterns = [
    path("profil/", ProfilView.as_view(), name="profil"),

    path(
        "auth/token/",
        StaffTokenView.as_view(),
        name="auth-token"
    ),

    path(
        "schema/",
        SpectacularAPIView.as_view(),
        name="schema"
    ),

    path(
        "docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui"
    ),

    path("", include(router.urls)),
]
