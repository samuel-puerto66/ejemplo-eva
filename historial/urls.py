from django.urls import path
from . import views

urlpatterns = [
    # Clientes
    path('clientes/', views.ClienteListCreateView.as_view(), name='cliente-list'),
    path('clientes/<int:pk>/', views.ClienteDetailView.as_view(), name='cliente-detail'),

    # Historiales
    path('historial/', views.HistorialListCreateView.as_view(), name='historial-list'),
    path('historial/<int:pk>/', views.HistorialDetailView.as_view(), name='historial-detail'),

    # Citas
    path('citas/', views.CitaListCreateView.as_view(), name='cita-list'),
    path('citas/<int:pk>/', views.CitaDetailView.as_view(), name='cita-detail'),

    # Recetas
    path('recetas/', views.RecetaListCreateView.as_view(), name='receta-list'),
    path('recetas/<int:pk>/', views.RecetaDetailView.as_view(), name='receta-detail'),
]
