from django.contrib import admin
from .models import Medico, Paciente

# Personalización del panel admin con marca VitalCare
admin.site.site_header = '🏥 VitalCare - Administración'
admin.site.site_title = 'VitalCare'
admin.site.index_title = 'Panel de Control VitalCare'

@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'especialidad', 'telefono', 'email']
    search_fields = ['nombre', 'apellido', 'especialidad']
    list_filter = ['especialidad']

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'apellido', 'rut', 'telefono', 'medico']
    search_fields = ['nombre', 'apellido', 'rut']
    list_filter = ['medico']