from django import forms
from .models import Categoria, Editorial, Autor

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