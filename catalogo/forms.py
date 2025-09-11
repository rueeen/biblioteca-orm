from django import forms
from .models import Categoria, Editorial, Autor, Libro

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
        fields = ['titulo', 'descripcion', 'portada', 'publicacion', 'autor', 'editorial', 'categoria'] 