from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    profesion = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Articulo(models.Model):
    titulo = models.CharField(max_length=30)
    texto = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"Artículo: {self.titulo}"

class Seccion(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return f"Sección: {self.nombre}"