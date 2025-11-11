from django import forms
# IMPORTA EL MÓDULO forms DE DJANGO PARA CREAR FORMULARIOS

from .models import Evento, Participante
# IMPORTA LOS MODELOS Evento Y Participante, QUE REPRESENTAN LAS TABLAS EN LA BASE DE DATOS

from datetime import date
# IMPORTA date PARA PODER VALIDAR LA FECHA DEL EVENTO

# Formulario para el evento


class EventoForm(forms.ModelForm):
    # CREA UN FORMULARIO BASADO EN EL MODELO Evento (ModelForm)

    class Meta:
        model = Evento
        fields = ['nombre', 'fecha', 'ubicacion']
        # ESPECIFICA LOS CAMPOS DEL MODELO QUE SE INCLUIRÁN EN EL FORMULARIO

    # Validar que la fecha sea futura
    def clean_fecha(self):
        # MÉTODO ESPECIAL PARA VALIDAR EL CAMPO 'fecha'
        fecha = self.cleaned_data['fecha']
        # OBTIENE EL VALOR LIMPIO DEL CAMPO 'fecha'

        if fecha <= date.today():
            # SI LA FECHA ES IGUAL O ANTERIOR A HOY, ES INVÁLIDA
            raise forms.ValidationError("La fecha del evento debe ser futura.")
            # LANZA UN ERROR DE VALIDACIÓN, QUE SE MOSTRARÁ EN LA PLANTILLA

        return fecha
        # SI LA FECHA ES VÁLIDA, SE RETORNA PARA SER GUARDADA


# Formulario para los participantes
class ParticipanteForm(forms.ModelForm):
    # CREA UN FORMULARIO BASADO EN EL MODELO Participante

    class Meta:
        model = Participante
        fields = ['nombre', 'email']
        # ESPECIFICA QUE SOLO SE INCLUIRÁN LOS CAMPOS 'nombre' Y 'email'
