from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserChangeForm
from blog.models import Avatar, Mensaje  # <--- IMPORTANTE: Agregamos Mensaje aquí

# --- Formularios de Modelos ---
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
    criterio_nombre = forms.CharField(max_length=30, label="Buscar por nombre")

# --- Formularios de Usuario ---
class UserEditForm(UserChangeForm):
    password = None 
    class Meta:
        model = User
        fields = ['email', 'last_name', 'first_name']
        help_texts = { 'username': None }

class AvatarForm(forms.ModelForm):
    class Meta:
        model = Avatar
        fields = ['imagen']

# --- NUEVO: Formulario de Contacto ---
class FormularioContacto(forms.ModelForm):
    class Meta:
        model = Mensaje
        fields = ['email', 'texto']
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'tu@email.com'}),
            'texto': forms.Textarea(attrs={'placeholder': 'Escribe tu mensaje aquí...', 'rows': 4}),
        }