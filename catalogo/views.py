from .forms import PrestamoForm
from .models import Prestamo, EstadoPrestamo, Libro
from datetime import timedelta
from django.utils.timezone import now
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria, Autor, Editorial, Libro
from .forms import CategoriaForm, EditorialForm, AutorForm, LibroForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

# ---------------Vistas para categoria---------------


@never_cache
@login_required
def categoria_list(request):
    categorias = Categoria.objects.all()
    return render(request, 'catalogo/categorias/categoria_list.html', {'categorias': categorias})


@never_cache
@login_required
def categoria_form(request):
    form = CategoriaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Se creo la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_form.html', {'form': form})


@never_cache
@login_required
def categoria_delete(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, "Se elimino la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_confirm_delete.html', {'categoria': categoria})


@never_cache
@login_required
def categoria_update(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Se actualizo la categoria.")
        return redirect('categoria-list')
    return render(request, 'catalogo/categorias/categoria_form.html', {'form': form})

# ---------------Vistas para editorial---------------


@never_cache
@login_required
def editorial_list(request):
    return render(request, 'catalogo/editorial_list.html')


@never_cache
@login_required
def editorial_form(request):
    form = EditorialForm(request.POST or None)
    return render(request, 'catalogo/editorial_form.html', {'form': form})

# ---------------Vistas para autor---------------


@never_cache
@login_required
def autor_list(request):
    return render(request, 'catalogo/autor/autor_list.html', {'autores': Autor.objects.all()})


@never_cache
@login_required
def autor_form(request):
    form = AutorForm(request.POST or None)
    return render(request, 'catalogo/autor/autor_form.html', {'form': form})

# ---------------Vistas para Libro---------------


@never_cache
@login_required
def libro_list(request):
    return render(request, 'catalogo/libro/libro_list.html', {'libros': Libro.objects.all()})


@never_cache
@login_required
def libro_create(request):
    form = LibroForm(request.POST or None, files=request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Se creo libro.")
        return redirect('libro-list')
    return render(request, 'catalogo/libro/libro_form.html', {'form': form})


# ---------------Vistas para prestamos---------------


def es_bibliotecario(user):
    return hasattr(user, "perfilusuario") and user.perfilusuario.es_bibliotecario


@login_required
def mis_prestamos(request):
    prestamos = Prestamo.objects.filter(usuario=request.user)
    return render(request, "catalogo/prestamos/mis_prestamos.html", {"prestamos": prestamos})


@login_required
@user_passes_test(es_bibliotecario)
def prestamos_list(request):
    prestamos = Prestamo.objects.all()
    return render(request, "catalogo/prestamos/prestamos_list.html", {"prestamos": prestamos})


@login_required
@user_passes_test(es_bibliotecario)
def registrar_prestamo(request):
    if request.method == "POST":
        form = PrestamoForm(request.POST)
        if form.is_valid():
            prestamo = form.save(commit=False)
            prestamo.bibliotecario = request.user
            prestamo.save()
            messages.success(
                request, f"Préstamo del libro '{prestamo.libro.titulo}' registrado con éxito.")
            return redirect("prestamos-list")
    else:
        form = PrestamoForm()

    return render(request, "catalogo/prestamos/prestamo_form.html", {"form": form})


@login_required
@user_passes_test(es_bibliotecario)
def devolver_prestamo(request, prestamo_id):
    prestamo = get_object_or_404(Prestamo, pk=prestamo_id)
    estado_devuelto = get_object_or_404(EstadoPrestamo, nombre="Devuelto")

    prestamo.estado_prestamo = estado_devuelto
    prestamo.fecha_devolucion_real = now().date()
    prestamo.save()

    messages.info(request, f"El libro '{prestamo.libro.titulo}' fue devuelto.")
    return redirect("prestamos-list")
