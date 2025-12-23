from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('crear-autor/', views.crear_autor, name='form_autor'),
    path('crear-categoria/', views.crear_categoria, name='form_categoria'),
    path('crear-post/', views.crear_post, name='form_post'),
    path('buscar-post/', views.buscar_post, name='buscar_post'),
]