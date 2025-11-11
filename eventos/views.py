# IMPORTA EL DECORADOR PARA REVISAR PERMISOS
from django.contrib.auth.decorators import permission_required
# PERMITE DEVOLVER UNA RESPUESTA SIMPLE DE TEXTO
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
# IMPORTA 'render' PARA MOSTRAR TEMPLATES, 'redirect' PARA REDIRECCIONAR Y 'get_object_or_404' PARA OBTENER OBJETOS O MOSTRAR ERROR 404

from django.forms import formset_factory
# IMPORTA 'formset_factory' PARA CREAR VARIOS FORMULARIOS DEL MISMO TIPO (FORMSET)

from .forms import EventoForm, ParticipanteForm
# IMPORTA LOS FORMULARIOS DEFINIDOS EN forms.py: EventoForm Y ParticipanteForm

from .models import Evento
# IMPORTA EL MODELO Evento PARA CONSULTAS EN LA BASE DE DATOS

from django.contrib.auth.decorators import login_required
# IMPORTA 'login_required' PARA PROTEGER VISTAS Y REQUERIR LOGIN

# ========================================
# VISTA DE INICIO (ACCESO LIBRE)
# ========================================


def inicio(request):
    # RENDERIZA EL TEMPLATE 'inicio.html' SIN NECESIDAD DE LOGIN
    return render(request, 'eventos/inicio.html')

# ========================================
# VISTA PARA REGISTRAR EVENTOS (REQUERIMIENTO: LOGIN)
# ========================================


@login_required(login_url='/login/')
# SI EL USUARIO NO ESTA LOGUEADO, REDIRIGE AL LOGIN
def registrar_evento(request):
    # CREA UN FORMSET DE PARTICIPANTES CON 2 FORMULARIOS VACIOS
    ParticipanteFormSet = formset_factory(ParticipanteForm, extra=2)

    if request.method == 'POST':
        # SI EL USUARIO ENVIA DATOS DEL FORMULARIO
        evento_form = EventoForm(request.POST)
        formset = ParticipanteFormSet(request.POST)

        if evento_form.is_valid() and formset.is_valid():
            # SI AMBOS FORMULARIOS SON VALIDOS, GUARDA EL EVENTO
            evento = evento_form.save()

            for form in formset:
                if form.cleaned_data:
                    # SI EL FORMULARIO TIENE DATOS, CREA EL PARTICIPANTE SIN GUARDAR AÚN
                    participante = form.save(commit=False)
                    participante.evento = evento
                    participante.save()
                    # GUARDA EL PARTICIPANTE ASOCIADO AL EVENTO

            # REDIRIGE A LA VISTA DE ÉXITO PASANDO EL ID DEL EVENTO
            return redirect('exito_evento', evento_id=evento.id)
    else:
        # SI ES LA PRIMERA VEZ QUE SE ABRE EL FORMULARIO, CREA FORMULARIOS VACIOS
        evento_form = EventoForm()
        formset = ParticipanteFormSet()

    # RENDERIZA EL TEMPLATE 'registrar_evento.html' CON LOS FORMULARIOS
    return render(request, 'eventos/registrar_evento.html', {
        'evento_form': evento_form,
        'formset': formset
    })

# ========================================
# VISTA DE ÉXITO (REQUERIMIENTO: LOGIN)
# ========================================


@login_required(login_url='/login/')
def exito_evento(request, evento_id):
    # OBTIENE EL EVENTO ESPECIFICO POR SU ID O MUESTRA 404 SI NO EXISTE
    evento = get_object_or_404(Evento, id=evento_id)
    # RENDERIZA EL TEMPLATE 'exito.html' PASANDO EL OBJETO EVENTO
    return render(request, 'eventos/exito.html', {'evento': evento})


# ========================================
# VISTA DE PRUEBA DE PERMISOS
# ========================================


@permission_required('eventos.add_evento', login_url='/login/', raise_exception=True)
def prueba_permisos(request):
    # ESTA VISTA SOLO PUEDE SER VISTA POR USUARIOS CON EL PERMISO 'add_evento'
    # SI EL USUARIO NO TIENE ESE PERMISO, SERÁ REDIRIGIDO AL LOGIN O VERÁ ERROR 403
    return HttpResponse("✅ Tienes permiso para CREAR eventos.")
# DEVUELVE UNA RESPUESTA SIMPLE DE TEXTO SI EL USUARIO TIENE EL PERMISO

# ========================================
# VISTA DE ERROR DE PERMISOS 403
# ========================================


def acceso_denegado(request, exception=None):
    # ESTA VISTA SE MUESTRA CUANDO EL USUARIO NO TIENE PERMISOS
    return render(request, 'eventos/acceso_denegado.html', status=403)
# RENDERIZA EL TEMPLATE 'acceso_denegado.html' CON ESTADO 403
# PARA INFORMAR AL USUARIO QUE NO TIENE PERMISO PARA ACCEDER A LA PÁGINA
