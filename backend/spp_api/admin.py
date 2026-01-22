from django.contrib import admin

from django.contrib import admin
from .models import Kelas, Siswa, Pembayaran

admin.site.register(Kelas)
admin.site.register(Siswa)
admin.site.register(Pembayaran)