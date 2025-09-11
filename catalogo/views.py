from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Autor, Editorial, Libro
from .forms import CategoriaForm, EditorialForm, AutorForm, LibroForm
from django.contrib import messages

# ---------------Vistas para categoria---------------
def categoria_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'catalogo/categorias/categoria_list.html', {'categorias': categorias})

def categoria_form(request):
    form = CategoriaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Se creo la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_form.html', {'form': form})

def categoria_delete(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, "Se elimino la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_confirm_delete.html', {'categoria': categoria})

def categoria_update(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Se actualizo la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_form.html', {'form': form})

# ---------------Vistas para editorial---------------
def editorial_list(request):
    return render(request, 'catalogo/editorial_list.html')

def editorial_form(request):
    form = EditorialForm(request.POST or None)
    return render(request, 'catalogo/editorial_form.html', {'form': form})

# ---------------Vistas para autor---------------
def autor_list(request):
    return render(request, 'catalogo/autor/autor_list.html',{'autores': Autor.objects.all()})

def autor_form(request):
    form = AutorForm(request.POST or None)
    return render(request, 'catalogo/autor/autor_form.html', {'form': form})

# ---------------Vistas para Libro---------------
def libro_list(request):
    return render(request, 'catalogo/libro/libro_list.html', {'libros': Libro.objects.all()})

def libro_create(request):
    form = LibroForm(request.POST or None, files=request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Se creo libro.")
        return redirect('libro-list')
    return render(request, 'catalogo/libro/libro_form.html', {'form':form})