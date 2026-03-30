# urls.py - URLs principales del proyecto
# Aquí conectamos las URLs del admin y de nuestra app 'gestion'

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),              # Panel de administración de Django
    path('', include('gestion.urls')),            # URLs de nuestra app gestion
]
