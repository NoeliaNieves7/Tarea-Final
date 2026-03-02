from django.urls import path
from . import views

urlpatterns = [
    path('mostrar/', views.mostrar_datos, name='mostrar_datos'),
]




