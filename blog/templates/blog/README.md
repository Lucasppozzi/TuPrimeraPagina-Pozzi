# TuPrimeraPagina + Pozzi

Este es un proyecto de Blog desarrollado en Django siguiendo el patrón MVT.

## Requisitos y Funcionalidades:
- **Modelos**: Se crearon 3 clases: Autor, Categoria y Post.
- **Formularios**: Se incluyeron formularios para cargar datos en las 3 clases y un formulario de búsqueda de Posts.
- **Herencia**: Se utilizó herencia de plantillas con un archivo `base.html`.
- **Estilo**: Interfaz moderna utilizando Bootstrap 5.

## Instrucciones de prueba:
1. Clonar el repositorio.
2. Crear y activar entorno virtual: `python -m venv venv` y `source venv/Scripts/activate`.
3. Instalar Django: `pip install django`.
4. Ejecutar migraciones: `python manage.py migrate`.
5. Iniciar servidor: `python manage.py runserver`.
6. Navegar a `http://127.0.0.1:8000/blog/`.