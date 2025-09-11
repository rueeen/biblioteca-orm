from django.db import models
import uuid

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
    
    def __str__(self):
        return f'{self.nombre} {self.apellido}'
    
class Libro(models.Model):
    isbn = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    titulo = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    publicacion = models.PositiveSmallIntegerField()
    portada = models.ImageField(upload_to='portadas')
    # relaciones
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT)
    editorial = models.ForeignKey(Editorial, on_delete=models.PROTECT)
    categoria = models.ManyToManyField(Categoria)