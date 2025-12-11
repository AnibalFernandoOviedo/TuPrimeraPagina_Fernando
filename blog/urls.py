from django.urls import path
from blog.views import mostrar_inicio, crear_autor, crear_articulo, crear_seccion, buscar_autor

urlpatterns = [
    path('', mostrar_inicio, name='inicio'),
    path('crear-autor/', crear_autor, name='crear_autor'),
    path('crear-articulo/', crear_articulo, name='crear_articulo'),
    path('crear-seccion/', crear_seccion, name='crear_seccion'),
    path('buscar-autor/', buscar_autor, name='buscar_autor'),
]