
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


# Membuat slug otomatis dan unik
def buat_slug(instance, teks):
    model = type(instance)
    dasar = slugify(teks)[:180] or "item"
    slug = dasar
    nomor = 1

    while model.objects.filter(slug=slug).exclude(
        pk=instance.pk
    ).exists():
        slug = f"{dasar}-{nomor}"
        nomor += 1

    return slug


# 1. Profil sekolah
class Profil(models.Model):
    JENIS = [
        ("PRM", "PRM"),
        ("pendidikan", "AUM Pendidikan"),
        ("kesehatan", "AUM Kesehatan"),
        ("sosial", "AUM Sosial"),
        ("ekonomi", "AUM Ekonomi"),
        ("lainnya", "AUM Lainnya"),
    ]

    id = models.PositiveSmallIntegerField(
        primary_key=True, default=1, editable=False
    )

    nama = models.CharField(max_length=200)
    nama_singkat = models.CharField(max_length=100)
    jenis = models.CharField(max_length=20, choices=JENIS)
    organisasi_induk = models.CharField(max_length=200, blank=True)
    tagline = models.CharField(max_length=200, blank=True)
    tentang = models.TextField(blank=True)
    sejarah = models.TextField(blank=True)
    visi = models.TextField(blank=True)
    misi = models.TextField(blank=True)

    alamat = models.TextField(blank=True)
    telepon = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    jam_layanan = models.CharField(max_length=200, blank=True)

    gambar_utama = models.ImageField(
        upload_to="profil/", blank=True
    )

    statistik_1_label = models.CharField(max_length=100, blank=True)
    statistik_1_nilai = models.PositiveIntegerField(null=True, blank=True)

    statistik_2_label = models.CharField(max_length=100, blank=True)
    statistik_2_nilai = models.PositiveIntegerField(null=True, blank=True)

    statistik_3_label = models.CharField(max_length=100, blank=True)
    statistik_3_nilai = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "Profil"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(id=1),
                name="profil_hanya_satu",
            )
        ]

    def __str__(self):
        return self.nama


# 2. Pengurus sekolah
class Pengurus(models.Model):
    nama = models.CharField(max_length=150)
    jabatan = models.CharField(max_length=150)
    periode = models.CharField(max_length=50, blank=True)
    foto = models.ImageField(
        upload_to="pengurus/", blank=True
    )
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name_plural = "Pengurus"

    def __str__(self):
        return f"{self.nama} - {self.jabatan}"


# 3. Layanan atau program sekolah
class Layanan(models.Model):
    nama = models.CharField(max_length=200)
    slug = models.SlugField(
        max_length=200, unique=True, blank=True
    )
    ringkasan = models.TextField()
    deskripsi = models.TextField()
    gambar = models.ImageField(
        upload_to="layanan/", blank=True
    )
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name_plural = "Layanan"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = buat_slug(self, self.nama)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nama


# Custom QuerySet untuk berita publik
class BeritaQuerySet(models.QuerySet):
    def terbit(self):
        return self.filter(
            status="terbit",
            tanggal_terbit__lte=timezone.now()
        )


# 4. Berita sekolah
class Berita(models.Model):
    STATUS = [
        ("draf", "Draf"),
        ("terbit", "Terbit"),
    ]

    judul = models.CharField(max_length=200)
    slug = models.SlugField(
        max_length=200, unique=True, blank=True
    )
    ringkasan = models.TextField()
    isi = models.TextField()
    gambar_sampul = models.ImageField(
        upload_to="berita/", blank=True
    )
    tanggal_terbit = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=10, choices=STATUS, default="draf"
    )

    objects = BeritaQuerySet.as_manager()

    class Meta:
        ordering = ["-tanggal_terbit", "-id"]
        verbose_name_plural = "Berita"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = buat_slug(self, self.judul)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.judul


# 5. Agenda sekolah
class Agenda(models.Model):
    nama_kegiatan = models.CharField(max_length=200)
    waktu_mulai = models.DateTimeField()
    tempat = models.CharField(max_length=200)
    keterangan = models.TextField(blank=True)

    class Meta:
        ordering = ["waktu_mulai"]
        verbose_name_plural = "Agenda"

    def __str__(self):
        return self.nama_kegiatan


# 6. Pesan masuk
class Pesan(models.Model):
    nama = models.CharField(max_length=150)
    email = models.EmailField()
    subjek = models.CharField(max_length=200)
    pesan = models.TextField()
    waktu_kirim = models.DateTimeField(auto_now_add=True)
    sudah_dibaca = models.BooleanField(default=False)

    class Meta:
        ordering = ["-waktu_kirim"]
        verbose_name_plural = "Pesan Masuk"

    def __str__(self):
        return self.subjek


# 7. Tautan terkait
class Tautan(models.Model):
    nama = models.CharField(max_length=150)
    url = models.URLField(max_length=500)
    urutan = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["urutan", "id"]
        verbose_name_plural = "Tautan"

    def __str__(self):
        return self.nama
