from django.db import models

from django.db import models

# 1. Tabel Kelas (Tabel Master Pertama)
class Kelas(models.Model):
    nama_kelas = models.CharField(max_length=50)
    jurusan = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nama_kelas} - {self.jurusan}"
    
    class Meta:
        verbose_name_plural = "Kelas"

# 2. Tabel Siswa (Berelasi dengan Kelas melalui ForeignKey)
class Siswa(models.Model):
    nisn = models.CharField(max_length=10, unique=True)
    nama = models.CharField(max_length=100)
    # on_delete=models.CASCADE artinya jika kelas dihapus, data siswa di kelas itu ikut terhapus
    kelas = models.ForeignKey(Kelas, on_delete=models.CASCADE, related_name='siswa_list')

    def __str__(self):
        return self.nama
    
    class Meta:
        verbose_name_plural = "Siswa"

# 3. Tabel Pembayaran (Berelasi dengan Siswa)
class Pembayaran(models.Model):
    siswa = models.ForeignKey(Siswa, on_delete=models.CASCADE, related_name='pembayaran_list')
    tgl_bayar = models.DateTimeField(auto_now_add=True) # Tanggal otomatis terisi saat bayar
    bulan_dibayar = models.CharField(max_length=20) # Contoh: "Januari 2024"
    jumlah_bayar = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.siswa.nama} - {self.bulan_dibayar}"
    
    class Meta:
        verbose_name_plural = "Pembayaran"
