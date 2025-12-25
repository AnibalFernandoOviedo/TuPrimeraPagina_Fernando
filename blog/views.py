from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from blog.models import Autor, Articulo, Seccion, Avatar, Mensaje
from blog.forms import (
    FormularioAutor, 
    FormularioArticulo, 
    FormularioSeccion, 
    FormularioBusqueda, 
    UserEditForm, 
    AvatarForm,
    FormularioContacto
)

# --- Auxiliares ---
def obtener_avatar(request):
    """Retorna la URL del avatar del usuario o una por defecto."""
    if request.user.is_authenticated:
        avatar = Avatar.objects.filter(user=request.user).last()
        if avatar:
            return avatar.imagen.url
    return "/static/blog/img/default-avatar.png"

# --- Vistas Públicas ---
def mostrar_inicio(request):
    return render(request, "blog/inicio.html", {"url_avatar": obtener_avatar(request)})

def about(request):
    return render(request, "blog/about.html", {"url_avatar": obtener_avatar(request)})

def contacto(request):
    """Vista para que los usuarios envíen mensajes de contacto."""
    if request.method == 'POST':
        formulario = FormularioContacto(request.POST)
        if formulario.is_valid():
            formulario.save()
            return render(request, "blog/contacto_exitoso.html", {"url_avatar": obtener_avatar(request)})
    else:
        formulario = FormularioContacto()
    return render(request, "blog/contacto.html", {"formulario": formulario, "url_avatar": obtener_avatar(request)})

# --- Gestión de Mensajes (Privado) ---
@login_required
def leer_mensajes(request):
    """Buzón de entrada para ver mensajes recibidos."""
    mensajes = Mensaje.objects.all().order_by('-enviado_el')
    return render(request, "blog/leer_mensajes.html", {"mensajes": mensajes, "url_avatar": obtener_avatar(request)})

@login_required
def eliminar_mensaje(request, mensaje_id):
    """Permite al admin borrar mensajes leídos."""
    mensaje = Mensaje.objects.get(id=mensaje_id)
    mensaje.delete()
    return redirect("leer_mensajes")

# --- CRUD Autores ---
@login_required
def leer_autores(request):
    autores = Autor.objects.all()
    return render(request, "blog/leer_autores.html", {"autores": autores, "url_avatar": obtener_avatar(request)})

@login_required
def crear_autor(request):
    if request.method == "POST":
        mi_formulario = FormularioAutor(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            autor = Autor(nombre=info["nombre"], apellido=info["apellido"], profesion=info["profesion"])
            autor.save()
            return redirect("leer_autores")
    else:
        mi_formulario = FormularioAutor()
    return render(request, "blog/crear_autor.html", {"formulario": mi_formulario, "url_avatar": obtener_avatar(request)})

@login_required
def eliminar_autor(request, autor_nombre):
    autor = Autor.objects.get(nombre=autor_nombre)
    autor.delete()
    return redirect("leer_autores")

@login_required
def editar_autor(request, autor_nombre):
    autor = Autor.objects.get(nombre=autor_nombre)
    if request.method == 'POST':
        mi_formulario = FormularioAutor(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            autor.nombre = info['nombre']
            autor.apellido = info['apellido']
            autor.profesion = info['profesion']
            autor.save()
            return redirect("leer_autores")
    else:
        mi_formulario = FormularioAutor(initial={'nombre': autor.nombre, 'apellido': autor.apellido, 'profesion': autor.profesion})
    return render(request, "blog/editar_autor.html", {"formulario": mi_formulario, "autor_nombre": autor_nombre, "url_avatar": obtener_avatar(request)})

# --- CRUD Artículos ---
@login_required
def leer_articulos(request):
    articulos = Articulo.objects.all()
    return render(request, "blog/leer_articulos.html", {"articulos": articulos, "url_avatar": obtener_avatar(request)})

@login_required
def crear_articulo(request):
    if request.method == "POST":
        mi_formulario = FormularioArticulo(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            articulo = Articulo(titulo=info["titulo"], texto=info["texto"], fecha=info["fecha"])
            articulo.save()
            return redirect("leer_articulos")
    else:
        mi_formulario = FormularioArticulo()
    return render(request, "blog/crear_articulo.html", {"formulario": mi_formulario, "url_avatar": obtener_avatar(request)})

@login_required
def eliminar_articulo(request, articulo_id):
    articulo = Articulo.objects.get(id=articulo_id)
    articulo.delete()
    return redirect("leer_articulos")

@login_required
def editar_articulo(request, articulo_id):
    articulo = Articulo.objects.get(id=articulo_id)
    if request.method == 'POST':
        mi_formulario = FormularioArticulo(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            articulo.titulo = info['titulo']
            articulo.texto = info['texto']
            articulo.fecha = info['fecha']
            articulo.save()
            return redirect("leer_articulos")
    else:
        mi_formulario = FormularioArticulo(initial={'titulo': articulo.titulo, 'texto': articulo.texto, 'fecha': articulo.fecha})
    return render(request, "blog/editar_articulo.html", {"formulario": mi_formulario, "articulo_id": articulo_id, "url_avatar": obtener_avatar(request)})

# --- CRUD Secciones ---
@login_required
def leer_secciones(request):
    secciones = Seccion.objects.all()
    return render(request, "blog/leer_secciones.html", {"secciones": secciones, "url_avatar": obtener_avatar(request)})

@login_required
def crear_seccion(request):
    if request.method == "POST":
        mi_formulario = FormularioSeccion(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            seccion = Seccion(nombre=info["nombre"])
            seccion.save()
            return redirect("leer_secciones")
    else:
        mi_formulario = FormularioSeccion()
    return render(request, "blog/crear_seccion.html", {"formulario": mi_formulario, "url_avatar": obtener_avatar(request)})

@login_required
def eliminar_seccion(request, seccion_id):
    seccion = Seccion.objects.get(id=seccion_id)
    seccion.delete()
    return redirect("leer_secciones")

# --- Usuarios y Búsqueda ---
def buscar_autor(request):
    if request.method == "GET" and "criterio_nombre" in request.GET:
        formulario = FormularioBusqueda(request.GET)
        if formulario.is_valid():
            busqueda = formulario.cleaned_data["criterio_nombre"]
            resultados = Autor.objects.filter(nombre__icontains=busqueda)
            return render(request, "blog/resultado_busqueda.html", {"resultados": resultados, "formulario": formulario, "url_avatar": obtener_avatar(request)})
    formulario = FormularioBusqueda()
    return render(request, "blog/buscar_autor.html", {"formulario": formulario, "url_avatar": obtener_avatar(request)})

def registro(request):
    if request.method == "POST":
        formulario = UserCreationForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect("inicio")
    else:
        formulario = UserCreationForm()
    return render(request, "blog/registro.html", {"formulario": formulario})

@login_required
def editar_perfil(request):
    usuario = request.user
    if request.method == 'POST':
        formulario = UserEditForm(request.POST, instance=usuario)
        if formulario.is_valid():
            formulario.save()
            return redirect('inicio')
    else:
        formulario = UserEditForm(instance=usuario)
    return render(request, "blog/editar_perfil.html", {"formulario": formulario, "url_avatar": obtener_avatar(request)})

@login_required
def agregar_avatar(request):
    if request.method == 'POST':
        formulario = AvatarForm(request.POST, request.FILES)
        if formulario.is_valid():
            Avatar.objects.filter(user=request.user).delete()
            avatar = Avatar(user=request.user, imagen=formulario.cleaned_data['imagen'])
            avatar.save()
            return redirect('inicio')
    else:
        formulario = AvatarForm()
    return render(request, "blog/agregar_avatar.html", {"formulario": formulario, "url_avatar": obtener_avatar(request)})