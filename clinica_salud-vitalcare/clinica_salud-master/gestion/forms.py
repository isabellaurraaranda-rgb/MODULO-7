# forms.py - Formularios para crear y editar médicos y pacientes
# Django genera los formularios a partir de los modelos automáticamente

from django import forms
from .models import Medico, Paciente


class MedicoForm(forms.ModelForm):
    """
    Formulario para crear y editar médicos.
    ModelForm genera los campos automáticamente desde el modelo.
    """
    class Meta:
        model = Medico
        # Campos que aparecerán en el formulario
        fields = ['nombre', 'apellido', 'especialidad', 'telefono', 'email']
        # Widgets para darle estilo Bootstrap a los campos
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el nombre'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el apellido'
            }),
            'especialidad': forms.Select(attrs={
                'class': 'form-select'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: +56912345678'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
        }
        # Etiquetas en español para los campos
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'especialidad': 'Especialidad',
            'telefono': 'Teléfono',
            'email': 'Correo Electrónico',
        }


class PacienteForm(forms.ModelForm):
    """
    Formulario para crear y editar pacientes.
    """
    class Meta:
        model = Paciente
        fields = ['nombre', 'apellido', 'rut', 'fecha_nacimiento', 'telefono', 'email', 'medico']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el nombre'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el apellido'
            }),
            'rut': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 12345678-9'
            }),
            'fecha_nacimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'     # Input tipo fecha del HTML5
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: +56912345678'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'medico': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'rut': 'RUT',
            'fecha_nacimiento': 'Fecha de Nacimiento',
            'telefono': 'Teléfono',
            'email': 'Correo Electrónico',
            'medico': 'Médico Asignado',
        }


class BusquedaForm(forms.Form):
    """
    Formulario simple para buscar médicos o pacientes por nombre.
    Usamos los filtros del ORM de Django en las vistas.
    """
    busqueda = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Buscar por nombre o apellido...'
        })
    )
