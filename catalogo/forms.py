from django.contrib.auth.models import User
from django import forms
from .models import Categoria, Editorial, Autor, Libro, Prestamo


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']


class EditorialForm(forms.ModelForm):
    class Meta:
        model = Editorial
        fields = ['nombre', 'pais', 'sitio_web']


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ['titulo', 'descripcion', 'portada',
                  'publicacion', 'autor', 'editorial', 'categoria']


class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = ["usuario", "libro", "fecha_programada", "estado_prestamo"]

        widgets = {
            "fecha_programada": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    # Personalizamos el queryset de usuario para excluir staff/superusuarios si quieres
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["usuario"].queryset = User.objects.filter(is_active=True)
        self.fields["libro"].widget.attrs.update({"class": "form-select"})
        self.fields["usuario"].widget.attrs.update({"class": "form-select"})
        self.fields["estado_prestamo"].widget.attrs.update(
            {"class": "form-select"})
