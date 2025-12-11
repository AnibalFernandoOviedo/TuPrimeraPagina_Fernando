from django import forms

class FormularioAutor(forms.Form):
    nombre = forms.CharField(max_length=30)
    apellido = forms.CharField(max_length=30)
    profesion = forms.CharField(max_length=30)

class FormularioArticulo(forms.Form):
    titulo = forms.CharField(max_length=30)
    texto = forms.CharField(widget=forms.Textarea)
    fecha = forms.DateField(widget=forms.SelectDateWidget)

class FormularioSeccion(forms.Form):
    nombre = forms.CharField(max_length=30)

class FormularioBusqueda(forms.Form):
    criterio_nombre = forms.CharField(max_length=30)