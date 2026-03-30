# tests.py - Pruebas automatizadas para los modelos Medico y Paciente
# Ejecutar con: python manage.py test gestion

from django.test import TestCase, Client
from django.urls import reverse
from .models import Medico, Paciente


class MedicoTestCase(TestCase):
    """
    Pruebas para el modelo Medico.
    Verificamos que el CRUD funciona correctamente.
    """

    def setUp(self):
        """
        setUp se ejecuta antes de cada prueba.
        Creamos un médico de ejemplo para usar en los tests.
        """
        self.medico = Medico.objects.create(
            nombre='Carlos',
            apellido='González',
            especialidad='medicina_general',
            telefono='+56912345678',
            email='carlos.gonzalez@clinica.cl'
        )
        self.client = Client()

    def test_crear_medico(self):
        """Prueba 1: Verificar que se puede crear un médico correctamente."""
        # Verificamos que el médico fue creado en la base de datos
        self.assertEqual(Medico.objects.count(), 1)
        # Verificamos que los datos guardados son correctos
        self.assertEqual(self.medico.nombre, 'Carlos')
        self.assertEqual(self.medico.apellido, 'González')
        self.assertEqual(self.medico.especialidad, 'medicina_general')

    def test_str_medico(self):
        """Prueba 2: Verificar que el método __str__ retorna el formato correcto."""
        # El método __str__ debe retornar 'Dr. Nombre Apellido'
        resultado = str(self.medico)
        self.assertEqual(resultado, 'Dr. Carlos González')

    def test_listar_medicos(self):
        """Prueba 3: Verificar que la vista de lista de médicos responde correctamente."""
        # Hacemos una solicitud GET a la lista de médicos
        response = self.client.get(reverse('medico_lista'))
        # Verificamos que la respuesta es exitosa (código 200)
        self.assertEqual(response.status_code, 200)
        # Verificamos que el médico aparece en la respuesta
        self.assertContains(response, 'Carlos')

    def test_eliminar_medico(self):
        """Prueba 4: Verificar que se puede eliminar un médico."""
        pk = self.medico.pk
        # Simulamos el envío del formulario de confirmación de eliminación
        response = self.client.post(reverse('medico_eliminar', args=[pk]))
        # Verificamos que redirige después de eliminar
        self.assertEqual(response.status_code, 302)
        # Verificamos que el médico ya no existe en la base de datos
        self.assertEqual(Medico.objects.count(), 0)

    def test_buscar_medico_por_nombre(self):
        """Prueba 5: Verificar que el filtro ORM busca médicos por nombre."""
        # Buscamos el médico usando el filtro icontains del ORM
        resultado = Medico.objects.filter(nombre__icontains='carlos')
        # Verificamos que encontró al menos un médico
        self.assertEqual(resultado.count(), 1)
        self.assertEqual(resultado.first().nombre, 'Carlos')

    def test_email_unico_medico(self):
        """Prueba 6: Verificar que no se pueden crear dos médicos con el mismo email."""
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            Medico.objects.create(
                nombre='Pedro',
                apellido='Soto',
                especialidad='cardiologia',
                telefono='+56911111111',
                email='carlos.gonzalez@clinica.cl'  # Email duplicado
            )

    def test_filtro_por_especialidad(self):
        """Prueba 7: Verificar filtro ORM por especialidad."""
        resultado = Medico.objects.filter(especialidad='medicina_general')
        self.assertEqual(resultado.count(), 1)

class PacienteTestCase(TestCase):
    """
    Pruebas para el modelo Paciente.
    Verificamos que el CRUD funciona correctamente.
    """

    def setUp(self):
        """
        setUp se ejecuta antes de cada prueba.
        Creamos un médico y un paciente de ejemplo.
        """
        # Primero creamos un médico para asignárselo al paciente
        self.medico = Medico.objects.create(
            nombre='Ana',
            apellido='Martínez',
            especialidad='pediatria',
            telefono='+56987654321',
            email='ana.martinez@clinica.cl'
        )
        # Luego creamos un paciente
        self.paciente = Paciente.objects.create(
            nombre='Juan',
            apellido='Pérez',
            rut='12345678-9',
            fecha_nacimiento='1990-05-15',
            telefono='+56911223344',
            email='juan.perez@email.com',
            medico=self.medico
        )
        self.client = Client()

    def test_crear_paciente(self):
        """Prueba 1: Verificar que se puede crear un paciente correctamente."""
        # Verificamos que el paciente fue creado en la base de datos
        self.assertEqual(Paciente.objects.count(), 1)
        # Verificamos los datos guardados
        self.assertEqual(self.paciente.nombre, 'Juan')
        self.assertEqual(self.paciente.rut, '12345678-9')
        # Verificamos que el médico asignado es correcto
        self.assertEqual(self.paciente.medico, self.medico)

    def test_str_paciente(self):
        """Prueba 2: Verificar que el método __str__ retorna el nombre completo."""
        resultado = str(self.paciente)
        self.assertEqual(resultado, 'Juan Pérez')

    def test_listar_pacientes(self):
        """Prueba 3: Verificar que la vista de lista de pacientes responde correctamente."""
        response = self.client.get(reverse('paciente_lista'))
        # La respuesta debe ser exitosa
        self.assertEqual(response.status_code, 200)
        # El paciente debe aparecer en la lista
        self.assertContains(response, 'Juan')

    def test_eliminar_paciente(self):
        """Prueba 4: Verificar que se puede eliminar un paciente."""
        pk = self.paciente.pk
        response = self.client.post(reverse('paciente_eliminar', args=[pk]))
        # Debe redirigir después de eliminar
        self.assertEqual(response.status_code, 302)
        # El paciente ya no debe existir
        self.assertEqual(Paciente.objects.count(), 0)

    def test_buscar_paciente_por_rut(self):
        """Prueba 5: Verificar que el filtro ORM busca pacientes por RUT."""
        # Buscamos el paciente por su RUT usando el ORM
        resultado = Paciente.objects.filter(rut__icontains='12345678')
        self.assertEqual(resultado.count(), 1)
        self.assertEqual(resultado.first().nombre, 'Juan')

    def test_paciente_sin_medico(self):
        """Prueba 6: Verificar que se puede crear un paciente sin médico asignado."""
        paciente_sin_medico = Paciente.objects.create(
            nombre='María',
            apellido='López',
            rut='98765432-1',
            fecha_nacimiento='1985-10-20',
            telefono='+56922334455',
            email='maria.lopez@email.com',
            medico=None  # Sin médico asignado
        )

        # Verificamos que el paciente existe y no tiene médico
        self.assertIsNone(paciente_sin_medico.medico)
        self.assertEqual(Paciente.objects.count(), 2)
        
    def test_rut_unico_paciente(self):
        """Prueba 7: Verificar que no se pueden crear dos pacientes con el mismo RUT."""
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            Paciente.objects.create(
                nombre='Pedro',
                apellido='Soto',
                rut='12345678-9',
                fecha_nacimiento='2000-01-01',
                telefono='+56911111111',
                email='pedro@email.com',
            )