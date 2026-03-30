#!/usr/bin/env python
"""manage.py - Utilidad de línea de comandos para tareas administrativas de Django."""

import os
import sys


def main():
    """Función principal para ejecutar comandos de Django."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se pudo importar Django. ¿Está instalado y activado el entorno virtual?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
