# cargoproject/urls.py

from django.contrib import admin
from django.urls import path, include
from . import views # Bu, önceki hatayı çözdü

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('dashboard/', include('management.urls')),
    
    # Giriş/Çıkış URL'leri
    path('accounts/', include('django.contrib.auth.urls')), 
    path('accounts/', include('accounts.urls')), 
    
    # Ana sayfa
    path('', views.home, name="home"),
    
    # <<< KRİTİK EKSİK SATIR: CARGOPOSTS URL'lerini Dahil Etme >>>
    # Kargo takip URL'lerinin (cargo_list, cargo_create, cargo_info) tanımı burada.
    path('', include('cargoposts.urls')),
]