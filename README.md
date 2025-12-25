Proyecto Final Python - Blog Personal (Django)

Este proyecto consiste en una aplicación web tipo CMS (Sistema de Gestión de Contenidos) desarrollada con Django.
El objetivo principal es permitir la administración dinámica de artículos, autores y secciones, además de gestionar perfiles de usuario y mensajería privada.
- Funcionalidades Principales

1. Gestión de Contenidos (CRUD Completo)

El sistema permite Crear, Leer, Actualizar y Eliminar registros de:

Artículos: Las publicaciones principales del blog.

Autores: Base de datos de redactores.

Secciones: Categorías para organizar el contenido (Tecnología, Deportes, Cocina, etc.).

2. Sistema de Usuarios

Registro y Login: Autenticación completa para usuarios.

Perfil de Usuario: Edición de datos personales (Nombre, Apellido, Email).

Avatar: Funcionalidad para subir y actualizar foto de perfil (requiere librería Pillow). La foto se visualiza en la barra de navegación.

3. Comunicación

Contacto: Formulario público para que los visitantes envíen mensajes.

Buzón de Entrada: Panel privado donde el administrador puede leer y borrar los mensajes recibidos.

-Modelos de Datos

El sistema se basa en 5 modelos:

Autor: (Nombre, Apellido, Profesión).

Articulo: (Título, Texto, Fecha).

Seccion: (Nombre de la categoría).

Mensaje: (Email, Texto, Fecha de envío).

Avatar: (Vinculado al Usuario, Imagen).

-Instrucciones de Instalación y Prueba

Sigue estos pasos para ejecutar el proyecto localmente:

Clonar el repositorio:
(O descargar el archivo .zip y descomprimirlo).

Instalar dependencias:
Es obligatorio instalar Pillow para el manejo de imágenes.

pip install Django Pillow


Migraciones de Base de Datos:

python manage.py makemigrations
python manage.py migrate


Iniciar el Servidor:

python manage.py runserver


Acceder al sitio:
Abre tu navegador en: http://127.0.0.1:8000/blog/

-Rutas para Probar (Navegación)

Una vez iniciado el servidor, puedes navegar por estas secciones:

Inicio: /blog/

Gestión de Artículos (Lista/Editar/Borrar): /blog/leer-articulos/

Gestión de Autores: /blog/leer-autores/

Gestión de Secciones: /blog/leer-secciones/

Contacto (Visitantes): /blog/contacto/

Buzón de Mensajes (Solo Admin): /blog/mensajes/

-Datos de Acceso (Admin / Superusuario)

Utiliza esta cuenta para probar todas las funcionalidades restringidas:

Usuario: fer

Contraseña: 1234

Alumno: Anibal Fernando Oviedo
Comisión: 87370
Curso: Py