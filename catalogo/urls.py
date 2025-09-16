from django.urls import path
from . import views

urlpatterns = [
    # urls para categoria
    path('', views.categoria_list, name="categoria-list"),
    path('categoria/crear/', views.categoria_form, name="categoria-create"),
    path('categoria/<int:id>/eliminar/',
         views.categoria_delete, name="categoria-delete"),
    path('categoria/<int:id>/actualizar/',
         views.categoria_update, name="categoria-update"),
    # urls para autor
    path('autor/', views.autor_list, name="autor-list"),
    path('autor/crear/', views.autor_form, name="autor-create"),
    # urls para libro
    path('libro/', views.libro_list, name="libro-list"),
    path('libro/crear/', views.libro_create, name="libro-create"),
    # urls par prestamos
    path("prestamos/", views.prestamos_list, name="prestamos-list"),
    path("mis-prestamos/", views.mis_prestamos, name="mis-prestamos"),
    path("prestamos/registrar/", views.registrar_prestamo,
         name="registrar-prestamo"),
    path("prestamos/devolver/<int:prestamo_id>/",
         views.devolver_prestamo, name="devolver-prestamo"),
]
