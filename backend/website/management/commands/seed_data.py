
from datetime import datetime
from zoneinfo import ZoneInfo

from django.core.management.base import BaseCommand
from django.db import transaction

from website.models import (
    Profil, Pengurus, Layanan,
    Berita, Agenda, Tautan
)


class Command(BaseCommand):
    help = "Memasukkan data riil SDIT Muhammadiyah Al-Kautsar"

    @transaction.atomic
    def handle(self, *args, **options):

        # 1. PROFIL SEKOLAH
        Profil.objects.get_or_create(
            pk=1,
            defaults={
                "nama": "SDIT Muhammadiyah Al-Kautsar",
                "nama_singkat": "SDIT Al-Kautsar",
                "jenis": "pendidikan",
                "organisasi_induk": "PDM Kabupaten Sukoharjo",
                "tagline": "The School of Excellence",

                "tentang": (
                    "SDIT Muhammadiyah Al-Kautsar merupakan "
                    "sekolah dasar Islam terpadu di Gumpang, "
                    "Kartasura, Kabupaten Sukoharjo. Sekolah "
                    "mengembangkan pendidikan akademik dan "
                    "pembentukan karakter Islami."
                ),

                "sejarah": (
                    "Gagasan pendirian sekolah muncul pada "
                    "tahun 2002 dari sejumlah tokoh masyarakat "
                    "Gumpang. Pada tahun 2003, gagasan tersebut "
                    "diwujudkan melalui pengembangan Madrasah "
                    "Ibtidaiyah Muhammadiyah 6 Gumpang menjadi "
                    "SDIT Muhammadiyah Al-Kautsar."
                ),

                "visi": (
                    "Mewujudkan generasi beriman, bertakwa, "
                    "berprestasi dalam ilmu pengetahuan dan "
                    "teknologi, berkarakter Islami, serta "
                    "peduli lingkungan."
                ),

                "misi": (
                    "Memperkuat pemahaman dan pengamalan Islam.\n"
                    "Menyelenggarakan pembelajaran kreatif dan efektif.\n"
                    "Mengembangkan kreativitas dan kemampuan siswa.\n"
                    "Menyelenggarakan pendidikan yang komprehensif.\n"
                    "Membentuk karakter Islami.\n"
                    "Menumbuhkan kepedulian terhadap lingkungan."
                ),

                "alamat": (
                    "Jl. Cendana II RT 03 RW 03, Gumpang, "
                    "Kecamatan Kartasura, Kabupaten Sukoharjo, "
                    "Jawa Tengah"
                ),

                "telepon": "02717652586",
                "email": "sditalkautsar@yahoo.com",
                "jam_layanan": "",

                "statistik_1_label": "Tahun Berdiri",
                "statistik_1_nilai": 2003,

                "statistik_2_label": "Siswa (Data Referensi)",
                "statistik_2_nilai": 705,

                "statistik_3_label": "Pendidik dan Tendik",
                "statistik_3_nilai": 53,
            }
        )

        self.stdout.write(
            self.style.SUCCESS("Profil berhasil disiapkan.")
        )

        # 2. PENGURUS
        Pengurus.objects.get_or_create(
            nama="Heru Nugroho, M.Pd.",
            defaults={
                "jabatan": "Kepala Sekolah (menurut profil resmi)",
                "periode": "",
                "urutan": 1,
            }
        )

        # 3. PROGRAM SEKOLAH
        programs = [
            (
                "Hizbul Wathan",
                "Ekstrakurikuler wajib kepanduan.",
                "Kegiatan kepanduan Muhammadiyah yang "
                "mendukung pengembangan kemandirian, "
                "kedisiplinan dan kerja sama."
            ),
            (
                "Tapak Suci",
                "Ekstrakurikuler wajib bela diri.",
                "Kegiatan pencak silat Muhammadiyah "
                "untuk mengembangkan keterampilan fisik "
                "dan kedisiplinan."
            ),
            (
                "Life Skills",
                "Pengembangan keterampilan hidup.",
                "Program ekstrakurikuler wajib untuk "
                "mengembangkan kemampuan praktis siswa."
            ),
            (
                "Tahfidz Club",
                "Pengembangan kemampuan menghafal Al-Qur'an.",
                "Ekstrakurikuler pilihan yang berfokus "
                "pada kegiatan hafalan Al-Qur'an."
            ),
            (
                "Robotik",
                "Pengenalan teknologi dan robotika.",
                "Ekstrakurikuler pilihan dalam bidang "
                "teknologi dan pengembangan kreativitas."
            ),
            (
                "English Club",
                "Pengembangan kemampuan bahasa Inggris.",
                "Ekstrakurikuler pilihan yang mendukung "
                "kemampuan berbahasa Inggris siswa."
            ),
            (
                "Panahan",
                "Ekstrakurikuler olahraga panahan.",
                "Kegiatan pilihan dalam bidang olahraga "
                "panahan."
            ),
            (
                "Renang",
                "Ekstrakurikuler olahraga renang.",
                "Kegiatan pilihan untuk mengembangkan "
                "keterampilan berenang."
            ),
        ]

        for urutan, program in enumerate(programs, start=1):
            nama, ringkasan, deskripsi = program

            Layanan.objects.get_or_create(
                nama=nama,
                defaults={
                    "ringkasan": ringkasan,
                    "deskripsi": deskripsi,
                    "urutan": urutan,
                }
            )

        self.stdout.write(
            self.style.SUCCESS("Program sekolah berhasil disiapkan.")
        )

        # 4. BERITA SEKOLAH
        berita_list = [
            (
                "Kunjungan SD Muhammadiyah 12 Semarang",
                "Al-Kautsar menerima kunjungan silaturahmi.",
                "Pada 14 Mei 2025, SDIT Muhammadiyah "
                "Al-Kautsar menerima kunjungan dari SD "
                "Muhammadiyah 12 Semarang.",
                2025, 5, 14
            ),
            (
                "Sumatif Akhir Jenjang Kelas 6",
                "Pelaksanaan evaluasi akhir jenjang.",
                "Siswa kelas 6 SDIT Muhammadiyah Al-Kautsar "
                "mengikuti Sumatif Akhir Jenjang tahun "
                "ajaran 2024/2025.",
                2025, 5, 9
            ),
            (
                "Peringatan Hari Pendidikan Nasional 2025",
                "Sekolah memperingati Hari Pendidikan Nasional.",
                "SDIT Muhammadiyah Al-Kautsar menyelenggarakan "
                "upacara dalam rangka memperingati "
                "Hari Pendidikan Nasional tahun 2025.",
                2025, 5, 9
            ),
            (
                "Peringatan Hari Kartini 2025",
                "Kegiatan sekolah memperingati Hari Kartini.",
                "SDIT Muhammadiyah Al-Kautsar melaksanakan "
                "kegiatan dalam rangka memperingati "
                "Hari Kartini tahun 2025.",
                2025, 5, 9
            ),
            (
                "Seminar Pendidikan FGM Sukoharjo",
                "Guru mengikuti seminar pendidikan.",
                "Guru SDIT Muhammadiyah Al-Kautsar mengikuti "
                "Seminar Nasional Pendidikan FGM "
                "Kabupaten Sukoharjo tahun 2025.",
                2025, 5, 9
            ),
            (
                "Silaturahmi Keluarga Besar Al-Kautsar",
                "Silaturahmi setelah Idulfitri 1446 H.",
                "PCM dan BPH Al-Kautsar menyelenggarakan "
                "kegiatan silaturahmi bersama guru SDIT "
                "dan SMP Muhammadiyah Al-Kautsar.",
                2025, 5, 9
            ),
            (
                "Kegiatan Dekorasi Ruang Kelas",
                "Penataan ruang kelas dan pojok karya.",
                "Pada 2 September 2024 dilaksanakan "
                "penilaian dekorasi ruang kelas dan "
                "pojok karya dengan keterlibatan "
                "wali kelas serta wali murid.",
                2024, 9, 2
            ),
            (
                "Pelatihan Kepenulisan Soal",
                "Guru belajar menyusun soal pembelajaran.",
                "Pada 24 Februari 2024, guru SDIT "
                "Muhammadiyah Al-Kautsar mengikuti "
                "kegiatan belajar kepenulisan soal.",
                2024, 2, 24
            ),
        ]

        wib = ZoneInfo("Asia/Jakarta")

        for item in berita_list:
            judul, ringkasan, isi, tahun, bulan, hari = item

            Berita.objects.get_or_create(
                judul=judul,
                defaults={
                    "ringkasan": ringkasan,
                    "isi": isi,
                    "tanggal_terbit": datetime(
                        tahun, bulan, hari, tzinfo=wib
                    ),
                    "status": "terbit",
                }
            )

        self.stdout.write(
            self.style.SUCCESS("Berita berhasil disiapkan.")
        )

        # 5. AGENDA TERDAHULU
        agenda_list = [
            (
                "Kunjungan SD Muhammadiyah 12 Semarang",
                2025, 5, 14,
                "Kegiatan silaturahmi antarsekolah."
            ),
            (
                "Penilaian Dekorasi Ruang Kelas",
                2024, 9, 2,
                "Penilaian dekorasi dan pojok karya kelas."
            ),
            (
                "Pelatihan Kepenulisan Soal",
                2024, 2, 24,
                "Kegiatan pengembangan kemampuan guru."
            ),
        ]

        for nama, tahun, bulan, hari, keterangan in agenda_list:
            Agenda.objects.get_or_create(
                nama_kegiatan=nama,
                waktu_mulai=datetime(
                    tahun, bulan, hari, tzinfo=wib
                ),
                defaults={
                    "tempat": "Belum terverifikasi",
                    "keterangan": (
                        keterangan
                        + " Jam mulai tidak dipublikasikan."
                    ),
                }
            )

        # 6. TAUTAN TERKAIT
        tautan_list = [
            (
                "Website Resmi SDIT Al-Kautsar",
                "https://alkautsarjaya.sch.id/"
            ),
            (
                "PDM Kabupaten Sukoharjo",
                "https://pdmsukoharjo.or.id/"
            ),
            (
                "Pimpinan Pusat Muhammadiyah",
                "https://muhammadiyah.or.id/"
            ),
        ]

        for urutan, item in enumerate(tautan_list, start=1):
            nama, url = item

            Tautan.objects.get_or_create(
                nama=nama,
                defaults={
                    "url": url,
                    "urutan": urutan,
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nSeed data SDIT Al-Kautsar berhasil!"
            )
        )

        self.stdout.write(f"Profil: {Profil.objects.count()}")
        self.stdout.write(f"Pengurus: {Pengurus.objects.count()}")
        self.stdout.write(f"Layanan: {Layanan.objects.count()}")
        self.stdout.write(f"Berita: {Berita.objects.count()}")
        self.stdout.write(f"Agenda: {Agenda.objects.count()}")
        self.stdout.write(f"Tautan: {Tautan.objects.count()}")
