from django.db import models
# IMPORTA EL MÓDULO models DE DJANGO PARA CREAR MODELOS (TABLAS EN LA BASE DE DATOS)

# Modelo para el evento


class Evento(models.Model):
    # MODELO QUE REPRESENTA UN EVENTO

    # Nombre obligatorio, máximo 100 caracteres
    nombre = models.CharField(max_length=100)
    # CAMPO DE TEXTO PARA EL NOMBRE DEL EVENTO, OBLIGATORIO, MÁXIMO 100 CARACTERES

    fecha = models.DateField()
    # CAMPO DE TIPO FECHA PARA LA FECHA DEL EVENTO, OBLIGATORIO

    ubicacion = models.CharField(
        max_length=200, blank=True, null=True)
    # CAMPO DE TEXTO PARA LA UBICACIÓN DEL EVENTO, OPCIONAL (PUEDE QUEDAR VACÍO)

    def __str__(self):
        return self.nombre
    # DEFINE CÓMO SE MUESTRA EL OBJETO EVENTO EN EL ADMIN O EN LISTAS

# Modelo para los participantes


class Participante(models.Model):
    evento = models.ForeignKey(
        Evento, on_delete=models.CASCADE, related_name='participantes')
    # RELACIÓN MUCHOS A UNO: CADA PARTICIPANTE PERTENECE A UN EVENTO
    # on_delete=models.CASCADE → SI SE BORRA EL EVENTO, SE BORRAN SUS PARTICIPANTES
    # related_name='participantes' → PERMITE ACCEDER DESDE EVENTO CON evento.participantes.all()

    nombre = models.CharField(max_length=100)
    # NOMBRE DEL PARTICIPANTE, OBLIGATORIO, MÁXIMO 100 CARACTERES

    email = models.EmailField()
    # EMAIL DEL PARTICIPANTE, OBLIGATORIO, VALIDA QUE SEA FORMATO CORRECTO

    def __str__(self):
        return f"{self.nombre} ({self.email})"
    # DEFINE CÓMO SE MUESTRA EL OBJETO PARTICIPANTE EN EL ADMIN O LISTAS
