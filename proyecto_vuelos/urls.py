from django.contrib import admin
from django.urls import path
from app_vuelos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('registrar/', views.registrar_vuelo, name='registrar'),
    path('listar/', views.listar_vuelos, name='listar'),
    path('estadisticas/', views.estadisticas, name='estadisticas'),
]