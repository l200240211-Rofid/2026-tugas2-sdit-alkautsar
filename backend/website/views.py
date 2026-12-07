
from django.utils import timezone
from rest_framework import (
    viewsets, generics, mixins, filters
)
from rest_framework.permissions import (
    AllowAny, BasePermission
)
from rest_framework.pagination import PageNumberPagination
from rest_framework.throttling import SimpleRateThrottle
from rest_framework.parsers import (
    JSONParser, MultiPartParser, FormParser
)
from rest_framework.authtoken.views import ObtainAuthToken

from .models import (
    Profil, Pengurus, Layanan,
    Berita, Agenda, Pesan, Tautan
)
from .serializers import (
    ProfilSerializer, PengurusSerializer,
    LayananSerializer, BeritaSerializer,
    AgendaSerializer, PesanSerializer,
    KelolaPesanSerializer, TautanSerializer,
    StaffTokenSerializer
)


# Custom permission
class IsStaff(BasePermission):
    message = "Akses hanya untuk staf."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


# Pagination: 6 berita per halaman
class BeritaPagination(PageNumberPagination):
    page_size = 6


# Maksimal 5 pesan per jam per IP
class PesanThrottle(SimpleRateThrottle):
    scope = "pesan"
    rate = "5/hour"

    def get_cache_key(self, request, view):
        return self.cache_format % {
            "scope": self.scope,
            "ident": self.get_ident(request)
        }


# Profil organisasi
class ProfilView(generics.RetrieveAPIView):
    queryset = Profil.objects.all()
    serializer_class = ProfilSerializer
    permission_classes = [AllowAny]

    def get_object(self):
        return generics.get_object_or_404(
            self.get_queryset(), pk=1
        )


# Daftar pengurus
class PengurusViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Pengurus.objects.all()
    serializer_class = PengurusSerializer
    permission_classes = [AllowAny]


# Daftar dan detail program
class LayananViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Layanan.objects.all()
    serializer_class = LayananSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"


# Berita publik
class BeritaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Berita.objects.terbit()
    serializer_class = BeritaSerializer
    permission_classes = [AllowAny]
    pagination_class = BeritaPagination
    lookup_field = "slug"
    filter_backends = [filters.SearchFilter]
    search_fields = ["judul", "isi"]

    def get_queryset(self):
        return Berita.objects.terbit()


# Agenda kegiatan
class AgendaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Agenda.objects.all()
    serializer_class = AgendaSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Agenda.objects.all()
        waktu = self.request.query_params.get("waktu")
        sekarang = timezone.now()

        if waktu == "akan-datang":
            return queryset.filter(
                waktu_mulai__gte=sekarang
            ).order_by("waktu_mulai")

        if waktu == "selesai":
            return queryset.filter(
                waktu_mulai__lt=sekarang
            ).order_by("-waktu_mulai")

        return queryset.order_by("waktu_mulai")


# Tautan terkait
class TautanViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tautan.objects.all()
    serializer_class = TautanSerializer
    permission_classes = [AllowAny]


# Formulir kontak publik
class PesanViewSet(
    mixins.CreateModelMixin,
    viewsets.GenericViewSet
):
    queryset = Pesan.objects.all()
    serializer_class = PesanSerializer
    permission_classes = [AllowAny]
    throttle_classes = [PesanThrottle]


# Login pengurus
class StaffTokenView(ObtainAuthToken):
    serializer_class = StaffTokenSerializer
    permission_classes = [AllowAny]


# CRUD berita khusus staf
class KelolaBeritaViewSet(viewsets.ModelViewSet):
    queryset = Berita.objects.all()
    serializer_class = BeritaSerializer
    permission_classes = [IsStaff]
    parser_classes = [
        JSONParser, MultiPartParser, FormParser
    ]


# Membaca dan menandai pesan
class KelolaPesanViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):
    queryset = Pesan.objects.all()
    serializer_class = KelolaPesanSerializer
    permission_classes = [IsStaff]
    http_method_names = [
        "get", "patch", "head", "options"
    ]
