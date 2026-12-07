
from rest_framework import serializers
from rest_framework.authtoken.serializers import AuthTokenSerializer
from rest_framework.exceptions import PermissionDenied

from .models import (
    Profil, Pengurus, Layanan,
    Berita, Agenda, Pesan, Tautan
)


class ProfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profil
        fields = "__all__"


class PengurusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pengurus
        fields = "__all__"


class LayananSerializer(serializers.ModelSerializer):
    class Meta:
        model = Layanan
        fields = "__all__"
        read_only_fields = ["slug"]


class BeritaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Berita
        fields = "__all__"
        read_only_fields = ["slug"]


class AgendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agenda
        fields = "__all__"


class PesanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pesan
        fields = ["nama", "email", "subjek", "pesan"]

    def validate_pesan(self, value):
        value = value.strip()

        if len(value) < 20:
            raise serializers.ValidationError(
                "Pesan minimal 20 karakter."
            )

        return value


class KelolaPesanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pesan
        fields = "__all__"
        read_only_fields = [
            "id", "nama", "email",
            "subjek", "pesan", "waktu_kirim"
        ]


class TautanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tautan
        fields = "__all__"


class StaffTokenSerializer(AuthTokenSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        if not data["user"].is_staff:
            raise PermissionDenied(
                "Login hanya diperbolehkan untuk staf."
            )

        return data
