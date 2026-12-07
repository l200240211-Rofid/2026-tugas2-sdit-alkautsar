
from django.contrib import admin

from .models import (
    Profil, Pengurus, Layanan,
    Berita, Agenda, Pesan, Tautan
)


# Identitas halaman admin
admin.site.site_header = "Admin SDIT Muhammadiyah Al-Kautsar"
admin.site.site_title = "Admin Al-Kautsar"
admin.site.index_title = "Dashboard Pengelolaan Website"


# 1. Admin Profil
@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ("nama", "jenis", "organisasi_induk")
    search_fields = ("nama", "organisasi_induk")

    def has_add_permission(self, request):
        return (
            super().has_add_permission(request)
            and not Profil.objects.exists()
        )

    def has_delete_permission(self, request, obj=None):
        return False


# 2. Admin Pengurus
@admin.register(Pengurus)
class PengurusAdmin(admin.ModelAdmin):
    list_display = ("nama", "jabatan", "periode", "urutan")
    search_fields = ("nama", "jabatan")
    list_filter = ("periode",)
    ordering = ("urutan",)


# 3. Admin Layanan
@admin.register(Layanan)
class LayananAdmin(admin.ModelAdmin):
    list_display = ("nama", "slug", "urutan")
    search_fields = ("nama", "deskripsi")

    prepopulated_fields = {
        "slug": ("nama",)
    }

    ordering = ("urutan",)


# 4. Admin Berita
@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = ("judul", "status", "tanggal_terbit")
    search_fields = ("judul", "isi")
    list_filter = ("status", "tanggal_terbit")
    date_hierarchy = "tanggal_terbit"

    prepopulated_fields = {
        "slug": ("judul",)
    }

    ordering = ("-tanggal_terbit",)


# 5. Admin Agenda
@admin.register(Agenda)
class AgendaAdmin(admin.ModelAdmin):
    list_display = ("nama_kegiatan", "waktu_mulai", "tempat")
    search_fields = ("nama_kegiatan", "tempat")
    list_filter = ("waktu_mulai",)


# 6. Admin Pesan
@admin.register(Pesan)
class PesanAdmin(admin.ModelAdmin):
    list_display = (
        "nama", "email", "subjek",
        "waktu_kirim", "sudah_dibaca"
    )

    search_fields = ("nama", "email", "subjek", "pesan")
    list_filter = ("sudah_dibaca", "waktu_kirim")

    readonly_fields = (
        "nama", "email", "subjek",
        "pesan", "waktu_kirim", "sudah_dibaca"
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


# 7. Admin Tautan
@admin.register(Tautan)
class TautanAdmin(admin.ModelAdmin):
    list_display = ("nama", "url", "urutan")
    search_fields = ("nama", "url")
    ordering = ("urutan",)
