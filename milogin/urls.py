"""
URL configuration for milogin project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""
URL configuration for milogin project.
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def inicio(request):
    return HttpResponse("""
        <h1>API Login System</h1>
        <h2>Endpoints disponibles:</h2>
        <ul>
            <li><a href='/api/usuarios/'>/api/usuarios/</a> - CRUD Usuarios</li>
            <li><a href='/api/roles/'>/api/roles/</a> - CRUD Roles</li>
            <li><b>POST /api/login/</b> - Iniciar sesión</li>
            <li><a href='/api/alumnos/'>/api/alumnos/</a> - CRUD Alumnos</li>
            <li><a href='/api/cursos/'>/api/cursos/</a> - CRUD Cursos</li>
            <li><a href='/api/asignaciones/'>/api/asignaciones/</a> - CRUD Asignaciones</li>
        </ul>
      
    """)

urlpatterns = [
    path('', inicio),
    path('admin/', admin.site.urls),
    path('api/', include('usuarios.urls')),
]