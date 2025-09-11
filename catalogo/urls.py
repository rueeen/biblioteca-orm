from django.urls import path
from . import views

urlpatterns = [
    # urls para categoria
    path('', views.categoria_list, name="categoria-list"),
    path('categoria/crear/', views.categoria_form, name="categoria-create"),
    path('categoria/<int:id>/eliminar/', views.categoria_delete, name="categoria-delete"),
    path('categoria/<int:id>/actualizar/', views.categoria_update, name="categoria-update"),
    # urls para autor
    path('autor/', views.autor_list, name="autor-list"),
    path('autor/crear/', views.autor_form, name="autor-create"),
    # urls para libro
    path('libro/', views.libro_list, name="libro-list"),
    path('libro/crear/', views.libro_create, name="libro-create"),
]
