# AE4_M6_ABPRO_MPA - Registro de Eventos

## Descripción
Esta es una **aplicación web desarrollada en Django** que permite registrar **eventos** y sus **participantes**.  
Cada evento tiene un nombre, fecha y ubicación (opcional).  
Se pueden agregar múltiples participantes, cada uno con nombre y correo electrónico.  

La aplicación utiliza plantillas (`templates`) reutilizables y un flujo sencillo para principiantes, mostrando confirmación cuando un evento se registra correctamente.

---

## Funcionalidades

- Registrar un **evento** con:
  - Nombre (máximo 100 caracteres)
  - Fecha (debe ser futura)
  - Ubicación (opcional)
- Agregar **participantes** al evento:
  - Nombre
  - Correo electrónico
- Validación de datos y manejo de errores
- Página de confirmación (`exito.html`) después de registrar un evento
- Plantillas reutilizables con `base.html`
- Navegación sencilla entre inicio, registro de eventos y página de éxito
- Sistema de **login/logout** para controlar acceso a vistas protegidas
- Redirección a página de **acceso denegado** para usuarios sin permisos

---

## Estructura de la aplicación
web_eventos/ # Proyecto Django principal
│
├── eventos/ # App principal que maneja eventos y participantes
│ ├── migrations/ # Migraciones de la app
│ ├── templates/ # Plantillas específicas de la app
│ │ └── eventos/
│ │ ├── inicio.html # Página de inicio
│ │ ├── registrar_evento.html # Formulario para registrar eventos
│ │ ├── exito.html # Página de confirmación
│ │ └── acceso_denegado.html # Página para usuarios sin permisos suficientes
│ ├── forms.py # Define formularios de eventos y participantes
│ ├── models.py # Define los modelos Evento y Participante
│ ├── views.py # Define las vistas para registrar eventos y mostrar éxito
│ └── urls.py # Define las rutas de la app
│
├── templates/ # Carpeta principal de templates
│ ├── base.html # Plantilla base, común a todas las páginas
│ └── registration/ # Carpeta para templates de autenticación de Django
│ └── login.html # Formulario de inicio de sesión
│
├── manage.py # Comando de gestión de Django
└── db.sqlite3 # Base de datos local (ignorada por .gitignore)

---

