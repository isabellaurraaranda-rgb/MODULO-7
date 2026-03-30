# models.py - Modelos de la base de datos
# Aquí definimos las tablas de la base de datos usando el ORM de Django

from django.db import models


class Medico(models.Model):
    """
    Modelo para representar a un médico de la clínica.
    Cada médico tiene un nombre, apellido, especialidad y datos de contacto.
    """
    # Opciones para las especialidades médicas
    ESPECIALIDADES = [
        ('medicina_general', 'Medicina General'),
        ('pediatria', 'Pediatría'),
        ('cardiologia', 'Cardiología'),
        ('dermatologia', 'Dermatología'),
        ('neurologia', 'Neurología'),
        ('traumatologia', 'Traumatología'),
        ('ginecologia', 'Ginecología'),
        ('oftalmologia', 'Oftalmología'),
    ]

    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    apellido = models.CharField(max_length=100, verbose_name='Apellido')
    especialidad = models.CharField(
        max_length=50,
        choices=ESPECIALIDADES,
        verbose_name='Especialidad'
    )
    telefono = models.CharField(max_length=15, verbose_name='Teléfono')
    email = models.EmailField(unique=True, verbose_name='Correo Electrónico')
    fecha_registro = models.DateField(auto_now_add=True, verbose_name='Fecha de Registro')

    class Meta:
        verbose_name = 'Médico'
        verbose_name_plural = 'Médicos'
        ordering = ['apellido', 'nombre']

    def __str__(self):
        # Retorna el nombre completo del médico
        return f'Dr. {self.nombre} {self.apellido}'

    def nombre_completo(self):
        """Retorna el nombre completo del médico."""
        return f'{self.nombre} {self.apellido}'


class Paciente(models.Model):
    """
    Modelo para representar a un paciente de la clínica.
    Cada paciente tiene datos personales y está asociado a un médico.
    """
    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    apellido = models.CharField(max_length=100, verbose_name='Apellido')
    rut = models.CharField(max_length=12, unique=True, verbose_name='RUT')
    fecha_nacimiento = models.DateField(verbose_name='Fecha de Nacimiento')
    telefono = models.CharField(max_length=15, verbose_name='Teléfono')
    email = models.EmailField(verbose_name='Correo Electrónico')
    # Relación con el modelo Medico (un paciente tiene un médico asignado)
    medico = models.ForeignKey(
        Medico,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='pacientes',
        verbose_name='Médico Asignado'
    )
    fecha_registro = models.DateField(auto_now_add=True, verbose_name='Fecha de Registro')

    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        ordering = ['apellido', 'nombre']

    def __str__(self):
        # Retorna el nombre completo del paciente
        return f'{self.nombre} {self.apellido}'

    def nombre_completo(self):
        """Retorna el nombre completo del paciente."""
        return f'{self.nombre} {self.apellido}'
