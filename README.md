# 🏥 VitalCare - Sistema de Gestión Clínica

Sistema web desarrollado con **Django + PostgreSQL** para la gestión de médicos y pacientes de la Clínica VitalCare.

> **Evaluación Modular 7** — Módulo: Acceso a Datos en Aplicaciones Python Django

---

## 📋 Descripción

VitalCare es una aplicación web que permite administrar médicos y pacientes de una clínica de salud. Implementa un CRUD completo con filtros ORM, panel de administración Django y tests automatizados.

---

## 🛠️ Tecnologías

| Tecnología | Versión |
|-----------|---------|
| Python | 3.14+ |
| Django | 6.0.3 |
| PostgreSQL | 18 |
| Bootstrap | 5.3 |
| psycopg2-binary | 2.9.11 |

---

## ✅ Funcionalidades

- **CRUD completo** para Médicos y Pacientes
- **Búsqueda con filtros ORM** por nombre, apellido, especialidad y RUT
- **Relación entre modelos** — Paciente asignado a Médico
- **Formularios con protección CSRF**
- **Panel de administración** personalizado VitalCare en `/admin/`
- **14 tests automatizados** con validaciones de modelos y vistas
- Interfaz responsive con **Bootstrap 5**

---

## 🚀 Instalación

### 1. Clonar el repositorio
```bash
git clone <URL-del-repositorio>
cd clinica_salud-master
```

### 2. Crear y activar entorno virtual
```bash
# Crear entorno virtual
python -m venv venv

# Windows CMD
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar PostgreSQL

Crea la base de datos en PostgreSQL:
```sql
CREATE DATABASE clinica_db;
GRANT ALL PRIVILEGES ON DATABASE clinica_db TO postgres;
```

Luego conectado a `clinica_db`:
```sql
GRANT ALL ON SCHEMA public TO postgres;
ALTER SCHEMA public OWNER TO postgres;
```

Edita `clinica/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'clinica_db',
        'USER': 'postgres',
        'PASSWORD': 'tu_contraseña',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
```

### 5. Aplicar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear superusuario
```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor
```bash
python manage.py runserver
```

Abre: **http://127.0.0.1:8000** 🌐

---

## 🌐 URLs del proyecto

| URL | Descripción |
|-----|-------------|
| `/` | Panel de inicio VitalCare |
| `/medicos/` | Lista de médicos |
| `/medicos/nuevo/` | Registrar médico |
| `/medicos/<id>/` | Detalle de médico |
| `/medicos/<id>/editar/` | Editar médico |
| `/medicos/<id>/eliminar/` | Eliminar médico |
| `/pacientes/` | Lista de pacientes |
| `/pacientes/nuevo/` | Registrar paciente |
| `/pacientes/<id>/` | Detalle de paciente |
| `/pacientes/<id>/editar/` | Editar paciente |
| `/pacientes/<id>/eliminar/` | Eliminar paciente |
| `/admin/` | Panel administración VitalCare |

---

## 🧪 Tests automatizados
```bash
python manage.py test gestion
```

**14 tests en total — todos pasan ✅**

### Modelo Médico (7 tests)
| Test | Descripción |
|------|-------------|
| `test_crear_medico` | Verifica creación correcta en BD |
| `test_str_medico` | Verifica formato `Dr. Nombre Apellido` |
| `test_listar_medicos` | Verifica respuesta HTTP 200 |
| `test_eliminar_medico` | Verifica eliminación y redirección |
| `test_buscar_medico_por_nombre` | Verifica filtro ORM `icontains` |
| `test_email_unico_medico` | Verifica unicidad de email |
| `test_filtro_por_especialidad` | Verifica filtro ORM por especialidad |

### Modelo Paciente (7 tests)
| Test | Descripción |
|------|-------------|
| `test_crear_paciente` | Verifica creación correcta en BD |
| `test_str_paciente` | Verifica formato nombre completo |
| `test_listar_pacientes` | Verifica respuesta HTTP 200 |
| `test_eliminar_paciente` | Verifica eliminación y redirección |
| `test_buscar_paciente_por_rut` | Verifica filtro ORM por RUT |
| `test_paciente_sin_medico` | Verifica paciente sin médico asignado |
| `test_rut_unico_paciente` | Verifica unicidad de RUT |

---

## 📁 Estructura del proyecto
```
clinica_salud-master/
├── manage.py
├── requirements.txt
├── README.md
├── clinica/                    # Configuración del proyecto
│   ├── settings.py             # Ajustes (BD, apps, etc.)
│   ├── urls.py                 # URLs principales
│   └── wsgi.py
└── gestion/                    # App principal
    ├── models.py               # Modelos: Medico y Paciente
    ├── views.py                # Vistas CRUD con filtros ORM
    ├── forms.py                # Formularios ModelForm
    ├── urls.py                 # URLs de la app
    ├── admin.py                # Panel admin personalizado
    ├── tests.py                # 14 tests automatizados
    └── templates/gestion/      # Templates con Bootstrap 5
        ├── base.html           # Template base VitalCare
        ├── inicio.html         # Panel de inicio
        ├── medico_lista.html
        ├── medico_form.html
        ├── medico_detalle.html
        ├── medico_eliminar.html
        ├── paciente_lista.html
        ├── paciente_form.html
        ├── paciente_detalle.html
        └── paciente_eliminar.html
```

---

## 👨‍💻 Autor

Isabella Urra Aranda

## 👨‍💻 Co-Autor
Basado en el trabajo y la ayuda del compañero Francisco Javier Moraga C.s
Evaluación Modular 7 — Acceso a Datos en Aplicaciones Python Django

---

*🏥 VitalCare — Sistema de Gestión Clínica © 2026*