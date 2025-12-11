from django.shortcuts import render, redirect
from blog.models import Autor, Articulo, Seccion
from blog.forms import FormularioAutor, FormularioArticulo, FormularioSeccion, FormularioBusqueda

def mostrar_inicio(request):
    return render(request, "blog/inicio.html")

def crear_autor(request):
    if request.method == "POST":
        mi_formulario = FormularioAutor(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            autor = Autor(nombre=info["nombre"], apellido=info["apellido"], profesion=info["profesion"])
            autor.save()
            return redirect("inicio")
    else:
        mi_formulario = FormularioAutor()
    
    return render(request, "blog/crear_autor.html", {"formulario": mi_formulario})

def crear_articulo(request):
    if request.method == "POST":
        mi_formulario = FormularioArticulo(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            articulo = Articulo(titulo=info["titulo"], texto=info["texto"], fecha=info["fecha"])
            articulo.save()
            return redirect("inicio")
    else:
        mi_formulario = FormularioArticulo()
    
    return render(request, "blog/crear_articulo.html", {"formulario": mi_formulario})

def crear_seccion(request):
    if request.method == "POST":
        mi_formulario = FormularioSeccion(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            seccion = Seccion(nombre=info["nombre"])
            seccion.save()
            return redirect("inicio")
    else:
        mi_formulario = FormularioSeccion()
    
    return render(request, "blog/crear_seccion.html", {"formulario": mi_formulario})

def buscar_autor(request):
    if request.method == "GET" and "criterio_nombre" in request.GET:
        formulario = FormularioBusqueda(request.GET)
        if formulario.is_valid():
            busqueda = formulario.cleaned_data["criterio_nombre"]
            resultados = Autor.objects.filter(nombre__icontains=busqueda)
            return render(request, "blog/resultado_busqueda.html", {"resultados": resultados, "formulario": formulario})
    
    formulario = FormularioBusqueda()
    return render(request, "blog/buscar_autor.html", {"formulario": formulario})