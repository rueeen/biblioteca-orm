from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Autor, Editorial
from .forms import CategoriaForm, EditorialForm, AutorForm

# Vistas para categoria
def categoria_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'catalogo/categoria_list.html', {'categorias': categorias})

def categoria_form(request):
    form = CategoriaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categoria-list')
    return render(request, 'catalogo/categoria_form.html', {'form': form})

def categoria_delete(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('categoria-list')
    return render(request, 'catalogo/categoria_confirm_delete.html', {'categoria': categoria})

def categoria_update(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('categoria-list')
    return render(request, 'catalogo/categoria_form.html', {'form': form})

# Vistas para editorial
def editorial_list(request):
    return render(request, 'catalogo/editorial_list.html')

def editorial_form(request):
    form = EditorialForm(request.POST or None)
    return render(request, 'catalogo/editorial_form.html', {'form': form})

# Vistas para autor
def autor_list(request):
    return render(request, 'catalogo/autor_list.html')

def autor_form(request):
    form = AutorForm(request.POST or None)
    return render(request, 'catalogo/autor_form.html', {'form': form})