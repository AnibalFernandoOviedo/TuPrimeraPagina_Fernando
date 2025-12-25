from django.urls import path
from blog.views import *
from django.contrib.auth.views import LogoutView, LoginView

urlpatterns = [
    path('', mostrar_inicio, name='inicio'),
    path('about/', about, name='about'),
    
    path('contacto/', contacto, name='contacto'),
    path('mensajes/', leer_mensajes, name='leer_mensajes'),
    path('eliminar-mensaje/<mensaje_id>/', eliminar_mensaje, name='eliminar_mensaje'),

    # CRUD Autores
    path('leer-autores/', leer_autores, name='leer_autores'),
    path('crear-autor/', crear_autor, name='crear_autor'),
    path('eliminar-autor/<autor_nombre>/', eliminar_autor, name='eliminar_autor'),
    path('editar-autor/<autor_nombre>/', editar_autor, name='editar_autor'),

    # CRUD Artículos
    path('leer-articulos/', leer_articulos, name='leer_articulos'),
    path('crear-articulo/', crear_articulo, name='crear_articulo'),
    path('eliminar-articulo/<articulo_id>/', eliminar_articulo, name='eliminar_articulo'),
    path('editar-articulo/<articulo_id>/', editar_articulo, name='editar_articulo'),

    # CRUD Secciones
    path('leer-secciones/', leer_secciones, name='leer_secciones'),
    path('crear-seccion/', crear_seccion, name='crear_seccion'),
    path('eliminar-seccion/<seccion_id>/', eliminar_seccion, name='eliminar_seccion'),

    # Usuarios y Perfil
    path('buscar-autor/', buscar_autor, name='buscar_autor'),
    path('login/', LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('registro/', registro, name='registro'),
    path('logout/', LogoutView.as_view(template_name='blog/logout.html'), name='logout'),
    path('editar-perfil/', editar_perfil, name='editar_perfil'),
    path('agregar-avatar/', agregar_avatar, name='agregar_avatar'),
]