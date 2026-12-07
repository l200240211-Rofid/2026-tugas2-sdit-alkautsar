
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.utils import timezone

from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token

from .models import Profil, Berita, Pesan


class WebsiteAPITest(APITestCase):

    def setUp(self):
        cache.clear()

        Profil.objects.create(
            nama="SDIT Muhammadiyah Al-Kautsar",
            nama_singkat="SDIT Al-Kautsar",
            jenis="pendidikan"
        )

        self.berita = Berita.objects.create(
            judul="Berita Pengujian",
            ringkasan="Ringkasan pengujian",
            isi="Isi berita untuk pengujian API.",
            status="terbit"
        )

        self.draf = Berita.objects.create(
            judul="Berita Draf",
            ringkasan="Ringkasan draf",
            isi="Isi berita draf",
            status="draf"
        )

        self.berita_masa_depan = Berita.objects.create(
            judul="Berita Masa Depan",
            ringkasan="Ringkasan",
            isi="Isi berita",
            status="terbit",
            tanggal_terbit=timezone.now() + timedelta(days=1)
        )

        User = get_user_model()

        self.staff = User.objects.create_user(
            username="staff_test",
            password="TestPassword2026!",
            is_staff=True
        )

        self.nonstaff = User.objects.create_user(
            username="user_test",
            password="TestPassword2026!",
            is_staff=False
        )

        self.staff_token = Token.objects.create(
            user=self.staff
        )

        self.nonstaff_token = Token.objects.create(
            user=self.nonstaff
        )

    # TEST 1: Semua endpoint publik
    def test_endpoint_publik(self):
        urls = [
            "/api/profil/",
            "/api/pengurus/",
            "/api/layanan/",
            "/api/berita/",
            "/api/agenda/?waktu=akan-datang",
            "/api/agenda/?waktu=selesai",
            "/api/tautan/",
        ]

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)

    # TEST 2: Berita draf dan masa depan tersembunyi
    def test_berita_tidak_terbit(self):
        response = self.client.get("/api/berita/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

        for berita in [self.draf, self.berita_masa_depan]:
            response = self.client.get(
                f"/api/berita/{berita.slug}/"
            )
            self.assertEqual(response.status_code, 404)

    # TEST 3: Pesan valid
    def test_pesan_valid(self):
        data = {
            "nama": "Pengunjung Test",
            "email": "test@example.com",
            "subjek": "Informasi Sekolah",
            "pesan": "Saya ingin mengetahui informasi program sekolah."
        }

        response = self.client.post(
            "/api/pesan/", data, format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Pesan.objects.count(), 1)

    # TEST 4: Pesan tidak valid
    def test_pesan_tidak_valid(self):
        data = {
            "nama": "Pengunjung Test",
            "email": "email-salah",
            "subjek": "Test",
            "pesan": "Halo"
        }

        response = self.client.post(
            "/api/pesan/", data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Pesan.objects.count(), 0)

    # TEST 5: Akses kelola tanpa token
    def test_kelola_tanpa_token(self):
        response = self.client.get(
            "/api/kelola/berita/"
        )

        self.assertEqual(response.status_code, 401)

    # TEST 6: Staff dapat membuat berita
    def test_staff_membuat_berita(self):
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {self.staff_token.key}"
        )

        data = {
            "judul": "Berita Baru Test",
            "ringkasan": "Ringkasan berita baru",
            "isi": "Isi berita baru untuk pengujian.",
            "status": "terbit"
        }

        response = self.client.post(
            "/api/kelola/berita/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 201)

        self.assertTrue(
            Berita.objects.filter(
                judul="Berita Baru Test"
            ).exists()
        )

    # TEST 7: Nonstaff ditolak
    def test_nonstaff_ditolak(self):
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {self.nonstaff_token.key}"
        )

        response = self.client.get(
            "/api/kelola/berita/"
        )

        self.assertEqual(response.status_code, 403)

    # TEST 8: Slug otomatis dan unik
    def test_slug_unik(self):
        berita_baru = Berita.objects.create(
            judul=self.berita.judul,
            ringkasan="Ringkasan",
            isi="Isi berita",
            status="terbit"
        )

        self.assertTrue(berita_baru.slug)

        self.assertNotEqual(
            self.berita.slug,
            berita_baru.slug
        )

    # TEST 9: Login staff
    def test_login_staff(self):
        response = self.client.post(
            "/api/auth/token/",
            {
                "username": "staff_test",
                "password": "TestPassword2026!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("token", response.data)
