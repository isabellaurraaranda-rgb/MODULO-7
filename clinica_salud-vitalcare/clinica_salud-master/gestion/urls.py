# urls.py - URLs de la app gestion
# Aquí definimos las rutas para cada vista del CRUD

from django.urls import path
from . import views

urlpatterns = [
    # Página de inicio
    path('', views.inicio, name='inicio'),

    # URLs para Médicos
    path('medicos/', views.medico_lista, name='medico_lista'),
    path('medicos/nuevo/', views.medico_crear, name='medico_crear'),
    path('medicos/<int:pk>/', views.medico_detalle, name='medico_detalle'),
    path('medicos/<int:pk>/editar/', views.medico_editar, name='medico_editar'),
    path('medicos/<int:pk>/eliminar/', views.medico_eliminar, name='medico_eliminar'),

    # URLs para Pacientes
    path('pacientes/', views.paciente_lista, name='paciente_lista'),
    path('pacientes/nuevo/', views.paciente_crear, name='paciente_crear'),
    path('pacientes/<int:pk>/', views.paciente_detalle, name='paciente_detalle'),
    path('pacientes/<int:pk>/editar/', views.paciente_editar, name='paciente_editar'),
    path('pacientes/<int:pk>/eliminar/', views.paciente_eliminar, name='paciente_eliminar'),
]
