"""
Django settings para web_eventos project.

Generado por 'django-admin startproject' usando Django 5.2.7.

Para más información sobre este archivo:
https://docs.djangoproject.com/en/5.2/topics/settings/

Para la lista completa de configuraciones:
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

from pathlib import Path

# RUTA BASE DEL PROYECTO
# base_dir se usa para construir rutas relativas en todo el proyecto
BASE_DIR = Path(__file__).resolve().parent.parent


# CONFIGURACIÓN RÁPIDA PARA DESARROLLO
# NO USAR EN PRODUCCIÓN, solo para pruebas locales
SECRET_KEY = 'django-insecure-c*z@2k)r&jd6oitejn23fm^s-g)*7c8u=#paea8^h&3(wdzou$'
# CLAVE SECRETA PARA FIRMA DE SESSIONS Y OTROS ELEMENTOS DE SEGURIDAD

DEBUG = True
# ACTIVAR EL MODO DEBUG PARA DESARROLLO

ALLOWED_HOSTS = []
# LISTA DE HOSTS PERMITIDOS, VACÍO EN DESARROLLO


# DEFINICIÓN DE APLICACIONES
INSTALLED_APPS = [
    'django.contrib.admin',  # ADMINISTRACIÓN DE DJANGO
    'django.contrib.auth',  # SISTEMA DE AUTENTICACIÓN DE USUARIOS
    'django.contrib.contenttypes',  # PERMITE MODELOS GENÉRICOS
    'django.contrib.sessions',  # GESTIÓN DE SESSIONS
    'django.contrib.messages',  # SISTEMA DE MENSAJES
    'django.contrib.staticfiles',  # GESTIÓN DE ARCHIVOS ESTÁTICOS
    'eventos',  # NUESTRA APP DE EVENTOS
    'widget_tweaks',  # MEJORAS PARA RENDERIZAR FORMULARIOS EN PLANTILLAS
]


# MIDDLEWARE
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # SEGURIDAD BÁSICA
    'django.contrib.sessions.middleware.SessionMiddleware',  # GESTIÓN DE SESSIONS
    'django.middleware.common.CommonMiddleware',  # FUNCIONALIDADES COMUNES
    'django.middleware.csrf.CsrfViewMiddleware',  # PROTECCIÓN CSRF
    # AUTENTICACIÓN DE USUARIOS
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',  # MENSAJES FLASH
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # PROTECCIÓN CLICKJACKING
]


# CONFIGURACIÓN DE URLS
ROOT_URLCONF = 'web_eventos.urls'
# ARCHIVO PRINCIPAL DE URLS DEL PROYECTO


# CONFIGURACIÓN DE PLANTILLAS
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # MOTOR DE PLANTILLAS
        'DIRS': [],  # LISTA DE CARPETAS PARA BUSCAR PLANTILLAS
        'APP_DIRS': True,  # BUSCAR PLANTILLAS DENTRO DE CADA APP
        'OPTIONS': {
            'context_processors': [
                # PERMITE USAR request EN PLANTILLAS
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',  # PERMITE USAR user EN PLANTILLAS
                # PERMITE USAR MENSAJES EN PLANTILLAS
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'web_eventos.wsgi.application'
# PUNTO DE ENTRADA WSGI PARA DESPLIEGUE


# BASE DE DATOS
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # MOTOR DE BASE DE DATOS SQLITE
        'NAME': BASE_DIR / 'db.sqlite3',  # UBICACIÓN DEL ARCHIVO DE BASE DE DATOS
    }
}


# VALIDACIÓN DE CONTRASEÑAS
AUTH_PASSWORD_VALIDATORS = [
    # EVITA CONTRASEÑAS SIMILARES A DATOS DEL USUARIO
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator', },
    # REQUERIR LONGITUD MÍNIMA
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', },
    # EVITA CONTRASEÑAS COMUNES
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator', },
    # EVITA CONTRASEÑAS SOLO NUMÉRICAS
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator', },
]


# INTERNACIONALIZACIÓN
LANGUAGE_CODE = 'en-us'  # IDIOMA DEL PROYECTO
TIME_ZONE = 'UTC'  # ZONA HORARIA
USE_I18N = True  # ACTIVAR INTERNACIONALIZACIÓN
USE_TZ = True  # ACTIVAR SOPORTE DE ZONAS HORARIAS


# ARCHIVOS ESTÁTICOS
STATIC_URL = 'static/'  # URL PARA ARCHIVOS ESTÁTICOS


# CONFIGURACIÓN DEFAULT
# TIPO DE CAMPO PRIMARY KEY POR DEFECTO
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# CONFIGURACIÓN DE AUTENTICACIÓN
LOGIN_URL = '/login/'  # REDIRECCIÓN SI EL USUARIO NO ESTÁ LOGUEADO
LOGIN_REDIRECT_URL = '/'  # REDIRECCIÓN DESPUÉS DE LOGIN CORRECTO
LOGOUT_REDIRECT_URL = '/'  # REDIRECCIÓN DESPUÉS DE LOGOUT


# CONFIGURACIONES DE SEGURIDAD ADICIONALES PARA DESARROLLO LOCAL
SECURE_SSL_REDIRECT = False  # NO REDIRIGE AUTOMÁTICAMENTE A HTTPS
SESSION_COOKIE_SECURE = False  # LAS COOKIES DE SESIÓN NO REQUIEREN HTTPS
CSRF_COOKIE_SECURE = False  # LAS COOKIES CSRF NO REQUIEREN HTTPS
