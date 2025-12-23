from django.shortcuts import render
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BuscaPostForm

def inicio(request):
    return render(request, "blog/inicio.html")

def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            autor = Autor(nombre=info['nombre'], apellido=info['apellido'], email=info['email'])
            autor.save()
            return render(request, "blog/inicio.html")
    else:
        form = AutorForm()
    return render(request, "blog/formulario.html", {"form": form, "titulo": "Autor"})

def crear_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            cat = Categoria(nombre=info['nombre'])
            cat.save()
            return render(request, "blog/inicio.html")
    else:
        form = CategoriaForm()
    return render(request, "blog/formulario.html", {"form": form, "titulo": "Categoría"})

def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            post = Post(titulo=info['titulo'], contenido=info['contenido'], fecha=info['fecha'])
            post.save()
            return render(request, "blog/inicio.html")
    else:
        form = PostForm()
    return render(request, "blog/formulario.html", {"form": form, "titulo": "Post"})

def buscar_post(request):
    if request.GET.get("titulo"):
        titulo_buscado = request.GET["titulo"]
        posts = Post.objects.filter(titulo__icontains=titulo_buscado)
        return render(request, "blog/resultado.html", {"posts": posts, "titulo": titulo_buscado})
    
    return render(request, "blog/buscar.html", {"form": BuscaPostForm()})