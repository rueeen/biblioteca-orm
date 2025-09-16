from datetime import date
from django.contrib.auth.models import User
from django.db import models
import uuid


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
    isbn = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False)
    titulo = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    publicacion = models.PositiveSmallIntegerField()
    portada = models.ImageField(upload_to='portadas')
    # relaciones
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT)
    editorial = models.ForeignKey(Editorial, on_delete=models.PROTECT)
    categoria = models.ManyToManyField(Categoria)


class EstadoPrestamo(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Prestamo(models.Model):
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_programada = models.DateField()
    fecha_devolucion_real = models.DateField(null=True, blank=True)
    renovaciones = models.PositiveSmallIntegerField(default=0)

    usuario = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="prestamos")
    bibliotecario = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="prestamos_registrados")
    libro = models.ForeignKey(Libro, on_delete=models.PROTECT)
    estado_prestamo = models.ForeignKey(
        EstadoPrestamo, on_delete=models.PROTECT)

    def atrasado(self):
        return self.fecha_devolucion_real is None and date.today() > self.fecha_programada

    def __str__(self):
        return f"{self.libro.titulo} ({self.usuario.username})"
