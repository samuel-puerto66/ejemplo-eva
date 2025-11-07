from django.shortcuts import render
from rest_framework import generics
from .models import Cliente, HistorialMedico, Cita, Receta
from .serializers import ClienteSerializer, HistorialMedicoSerializer, CitaSerializer, RecetaSerializer

# Clientes
class ClienteListCreateView(generics.ListCreateAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class ClienteDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

# Historial (ya lo tenías)
class HistorialListCreateView(generics.ListCreateAPIView):
    queryset = HistorialMedico.objects.all().order_by('-fecha')
    serializer_class = HistorialMedicoSerializer

class HistorialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = HistorialMedico.objects.all()
    serializer_class = HistorialMedicoSerializer

# Citas
class CitaListCreateView(generics.ListCreateAPIView):
    queryset = Cita.objects.all().order_by('-fecha')
    serializer_class = CitaSerializer

class CitaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer

# Recetas
class RecetaListCreateView(generics.ListCreateAPIView):
    queryset = Receta.objects.all().order_by('-fecha')
    serializer_class = RecetaSerializer

class RecetaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Receta.objects.all()
    serializer_class = RecetaSerializer

