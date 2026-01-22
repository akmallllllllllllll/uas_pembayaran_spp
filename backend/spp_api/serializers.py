from rest_framework import serializers
from .models import Kelas, Siswa, Pembayaran

class KelasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kelas
        fields = '__all__'

class SiswaSerializer(serializers.ModelSerializer):
    # Menampilkan detail kelas, bukan cuma ID-nya saja
    kelas_detail = KelasSerializer(source='kelas', read_only=True)

    class Meta:
        model = Siswa
        fields = ['id', 'nisn', 'nama', 'kelas', 'kelas_detail']

class PembayaranSerializer(serializers.ModelSerializer):
    # Menampilkan detail siswa agar di Frontend muncul namanya, bukan ID
    siswa_detail = SiswaSerializer(source='siswa', read_only=True)

    class Meta:
        model = Pembayaran
        fields = ['id', 'siswa', 'siswa_detail', 'tgl_bayar', 'bulan_dibayar', 'jumlah_bayar']