# wsgi.py - Configuración para el servidor web WSGI

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'clinica.settings')

application = get_wsgi_application()
