# views.py - Vistas del CRUD para Médicos y Pacientes
# Usamos vistas basadas en funciones (FBV) para mayor claridad

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Medico, Paciente
from .forms import MedicoForm, PacienteForm, BusquedaForm


# =============================================
# VISTAS DE LA PÁGINA DE INICIO
# =============================================

def inicio(request):
    """Vista de la página principal con resumen de la clínica."""
    # Contamos cuántos médicos y pacientes hay en la base de datos
    total_medicos = Medico.objects.count()
    total_pacientes = Paciente.objects.count()

    contexto = {
        'total_medicos': total_medicos,
        'total_pacientes': total_pacientes,
    }
    return render(request, 'gestion/inicio.html', contexto)


# =============================================
# VISTAS PARA MÉDICOS (CRUD)
# =============================================

def medico_lista(request):
    """
    Lista todos los médicos.
    Permite buscar por nombre o apellido usando filtros del ORM.
    """
    # Creamos el formulario de búsqueda
    form_busqueda = BusquedaForm(request.GET)
    # Obtenemos todos los médicos de la base de datos
    medicos = Medico.objects.all()

    # Si el usuario escribió algo en el buscador, filtramos los resultados
    if form_busqueda.is_valid():
        termino = form_busqueda.cleaned_data.get('busqueda')
        if termino:
            # Usamos filtros del ORM: icontains = busca sin importar mayúsculas/minúsculas
            medicos = medicos.filter(
                nombre__icontains=termino
            ) | medicos.filter(
                apellido__icontains=termino
            ) | medicos.filter(
                especialidad__icontains=termino
            )

    contexto = {
        'medicos': medicos,
        'form_busqueda': form_busqueda,
    }
    return render(request, 'gestion/medico_lista.html', contexto)


def medico_detalle(request, pk):
    """Muestra los detalles de un médico específico."""
    # get_object_or_404 busca el médico por su id (pk), si no existe lanza error 404
    medico = get_object_or_404(Medico, pk=pk)
    # También mostramos los pacientes asignados a este médico
    pacientes = medico.pacientes.all()
    contexto = {
        'medico': medico,
        'pacientes': pacientes,
    }
    return render(request, 'gestion/medico_detalle.html', contexto)


def medico_crear(request):
    """Vista para crear un nuevo médico."""
    if request.method == 'POST':
        # Si el formulario fue enviado, lo procesamos
        form = MedicoForm(request.POST)
        if form.is_valid():
            # Si los datos son válidos, guardamos en la base de datos
            form.save()
            messages.success(request, '¡Médico registrado exitosamente!')
            return redirect('medico_lista')
        else:
            messages.error(request, 'Por favor corrija los errores del formulario.')
    else:
        # Si es una solicitud GET, mostramos el formulario vacío
        form = MedicoForm()

    contexto = {
        'form': form,
        'titulo': 'Registrar Médico',
        'accion': 'Registrar',
    }
    return render(request, 'gestion/medico_form.html', contexto)


def medico_editar(request, pk):
    """Vista para editar los datos de un médico existente."""
    # Buscamos el médico que queremos editar
    medico = get_object_or_404(Medico, pk=pk)

    if request.method == 'POST':
        # Pasamos instance=medico para que Django actualice ese médico y no cree uno nuevo
        form = MedicoForm(request.POST, instance=medico)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Médico actualizado exitosamente!')
            return redirect('medico_detalle', pk=medico.pk)
        else:
            messages.error(request, 'Por favor corrija los errores del formulario.')
    else:
        # Mostramos el formulario con los datos actuales del médico
        form = MedicoForm(instance=medico)

    contexto = {
        'form': form,
        'titulo': f'Editar Médico: {medico}',
        'accion': 'Guardar Cambios',
        'medico': medico,
    }
    return render(request, 'gestion/medico_form.html', contexto)


def medico_eliminar(request, pk):
    """Vista para eliminar un médico."""
    medico = get_object_or_404(Medico, pk=pk)

    if request.method == 'POST':
        # Solo eliminamos si el usuario confirmó la eliminación
        nombre = str(medico)
        medico.delete()
        messages.success(request, f'Médico {nombre} eliminado correctamente.')
        return redirect('medico_lista')

    # Mostramos página de confirmación antes de eliminar
    return render(request, 'gestion/medico_eliminar.html', {'medico': medico})


# =============================================
# VISTAS PARA PACIENTES (CRUD)
# =============================================

def paciente_lista(request):
    """
    Lista todos los pacientes.
    Permite buscar por nombre, apellido o RUT usando filtros del ORM.
    """
    form_busqueda = BusquedaForm(request.GET)
    pacientes = Paciente.objects.all()

    # Filtramos si hay término de búsqueda
    if form_busqueda.is_valid():
        termino = form_busqueda.cleaned_data.get('busqueda')
        if termino:
            # Usamos filtros del ORM con icontains para búsqueda flexible
            pacientes = pacientes.filter(
                nombre__icontains=termino
            ) | pacientes.filter(
                apellido__icontains=termino
            ) | pacientes.filter(
                rut__icontains=termino
            )

    contexto = {
        'pacientes': pacientes,
        'form_busqueda': form_busqueda,
    }
    return render(request, 'gestion/paciente_lista.html', contexto)


def paciente_detalle(request, pk):
    """Muestra los detalles de un paciente específico."""
    paciente = get_object_or_404(Paciente, pk=pk)
    return render(request, 'gestion/paciente_detalle.html', {'paciente': paciente})


def paciente_crear(request):
    """Vista para registrar un nuevo paciente."""
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Paciente registrado exitosamente!')
            return redirect('paciente_lista')
        else:
            messages.error(request, 'Por favor corrija los errores del formulario.')
    else:
        form = PacienteForm()

    contexto = {
        'form': form,
        'titulo': 'Registrar Paciente',
        'accion': 'Registrar',
    }
    return render(request, 'gestion/paciente_form.html', contexto)


def paciente_editar(request, pk):
    """Vista para editar los datos de un paciente existente."""
    paciente = get_object_or_404(Paciente, pk=pk)

    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Paciente actualizado exitosamente!')
            return redirect('paciente_detalle', pk=paciente.pk)
        else:
            messages.error(request, 'Por favor corrija los errores del formulario.')
    else:
        form = PacienteForm(instance=paciente)

    contexto = {
        'form': form,
        'titulo': f'Editar Paciente: {paciente}',
        'accion': 'Guardar Cambios',
        'paciente': paciente,
    }
    return render(request, 'gestion/paciente_form.html', contexto)


def paciente_eliminar(request, pk):
    """Vista para eliminar un paciente."""
    paciente = get_object_or_404(Paciente, pk=pk)

    if request.method == 'POST':
        nombre = str(paciente)
        paciente.delete()
        messages.success(request, f'Paciente {nombre} eliminado correctamente.')
        return redirect('paciente_lista')

    return render(request, 'gestion/paciente_eliminar.html', {'paciente': paciente})
