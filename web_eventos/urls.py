from django.contrib import admin
# IMPORTA EL PANEL DE ADMINISTRACIÓN DE DJANGO

from django.urls import path, include
# IMPORTA LAS FUNCIONES NECESARIAS PARA DEFINIR RUTAS:
# path() PARA CREAR RUTAS INDIVIDUALES
# include() PARA INCLUIR URLs DE OTRAS APLICACIONES

from django.contrib.auth import views as auth_views
# IMPORTA LAS VISTAS DE AUTENTICACIÓN DE DJANGO (LOGIN Y LOGOUT)

urlpatterns = [
    path('admin/', admin.site.urls),
    # RUTA PARA ACCEDER AL PANEL DE ADMINISTRACIÓN DE DJANGO

    path('', include('eventos.urls')),
    # INCLUYE LAS RUTAS DEFINIDAS EN LA APLICACIÓN "eventos"

    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    # RUTA PARA INICIAR SESIÓN USANDO EL TEMPLATE PERSONALIZADO 'login.html'

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # RUTA PARA CERRAR SESIÓN. REDIRIGE AUTOMÁTICAMENTE SEGÚN LOGOUT_REDIRECT_URL
]

handler403 = 'eventos.views.acceso_denegado'
# MANEJA EL ERROR 403 (ACCESO DENEGADO) CON LA VISTA 'acceso_denegado' DEFINIDA EN eventos/views.py
