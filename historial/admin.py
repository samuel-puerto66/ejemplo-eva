from django.contrib import admin
from .models import Cliente, HistorialMedico, Cita, Receta

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'documento')
    search_fields = ('nombre','documento')

@admin.register(HistorialMedico)
class HistorialAdmin(admin.ModelAdmin):
    list_display = ('id','paciente','fecha')

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ('id','paciente','fecha')

@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ('id','paciente','fecha')
