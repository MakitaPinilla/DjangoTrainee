from django.urls import path
# IMPORTA LA FUNCIÓN path, QUE PERMITE DEFINIR RUTAS URL PARA LA APP

from . import views
# IMPORTA EL MÓDULO views DE LA MISMA APP
# AQUÍ SE ENCUENTRAN LAS FUNCIONES QUE MANEJAN LA LÓGICA DE CADA RUTA

urlpatterns = [
    path('', views.inicio, name='inicio'),
    # RUTA RAÍZ DE LA APP (/)
    # CUANDO EL USUARIO ACCEDE A LA PÁGINA PRINCIPAL, SE EJECUTA LA VISTA 'inicio'
    # EL NAME 'inicio' PERMITE REFERENCIAR ESTA RUTA DESDE LOS TEMPLATES CON {% url 'inicio' %}

    path('registrar/', views.registrar_evento, name='registrar_evento'),
    # RUTA PARA MOSTRAR EL FORMULARIO DE REGISTRO DE EVENTOS
    # CUANDO EL USUARIO ACCEDE A /registrar/, SE EJECUTA LA VISTA 'registrar_evento'

    path('exito/<int:evento_id>/', views.exito_evento, name='exito_evento'),
    # RUTA PARA MOSTRAR LA PÁGINA DE ÉXITO DESPUÉS DE GUARDAR UN EVENTO
    # <int:evento_id> CAPTURA EL ID DEL EVENTO PARA MOSTRAR SU INFORMACIÓN ESPECÍFICA
    # EL NAME 'exito_evento' PERMITE REFERENCIAR ESTA RUTA DESDE LOS TEMPLATES CON {% url 'exito_evento' evento.id %}

    path('prueba/', views.prueba_permisos, name='prueba_permisos'),
    # RUTA DE PRUEBA PARA VERIFICAR PERMISOS DE USUARIO
    # CUANDO EL USUARIO ACCEDE A /prueba/, SE EJECUTA LA VISTA 'prueba_permisos'
]
