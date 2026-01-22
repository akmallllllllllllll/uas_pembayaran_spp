from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import KelasViewSet, SiswaViewSet, PembayaranViewSet

router = DefaultRouter()
router.register(r'kelas', KelasViewSet)
router.register(r'siswa', SiswaViewSet)
router.register(r'pembayaran', PembayaranViewSet)

urlpatterns = [
    path('', include(router.urls)),
]