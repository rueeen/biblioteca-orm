from django.db import models

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    descripcion = models.TextField()
    
    def __str__(self):
        return self.nombre
    
class Editorial(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    pais = models.CharField(max_length=60)
    sitio_web = models.URLField()
    
    def __str__(self):
        return self.nombre
    
class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)    
    nacionalidad = models.CharField(max_length=100)
    