from django.db import models
from django.contrib.auth.models import User

# Modelo para los autores
class Autor(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    profesion = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Modelo para los artículos
class Articulo(models.Model):
    titulo = models.CharField(max_length=30)
    texto = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"{self.titulo}"

# Modelo para las secciones
class Seccion(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.nombre}"

# --- MODELO MENSAJE (EL QUE FALTABA) ---
class Mensaje(models.Model):
    email = models.EmailField()
    texto = models.TextField()
    enviado_el = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Mensaje de {self.email}"

# Modelo para el Avatar
class Avatar(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to='avatares', null=True, blank=True)

    def __str__(self):
        return f"Avatar de: {self.user.username}"