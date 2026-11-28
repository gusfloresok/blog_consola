# Blog por consola

Sistema de blog por consola hecho en Python. Permite ver todos los posts, buscar por título, filtrar por tag, crear nuevos posts, validar la estructura de los posts y guardarlos en un archivo JSON.

## Cómo clonar el proyecto

```
git clone https://github.com/gusfloresok/blog_consola.git
cd blog_consola
```

## Cómo ejecutarlo

Desde la carpeta `blog_consola/`, ejecutar:

```
python main.py
```

## Estructura del proyecto

```
blog_consola/
│
├── main.py
├── README.md
├── posts.json
├── .gitignore
│
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── modelos.py
    ├── operaciones.py
    └── validaciones.py
```

## Qué hace cada archivo

- `main.py`: archivo principal que se ejecuta. Carga los posts, crea el objeto `Blog` y maneja el flujo del menú.
- `posts.json`: archivo donde se guardan los posts.
- `.gitignore`: evita que se suba la carpeta `__pycache__/` al repositorio.
- `blog/__init__.py`: permite que Python reconozca la carpeta `blog` como un paquete.
- `blog/datos.py`: carga y guarda los posts en `posts.json`. También tiene los estados permitidos y las etiquetas del blog.
- `blog/menu.py`: muestra el menú y pide al usuario todos los datos por consola (opción, búsqueda, tag y datos de un post nuevo).
- `blog/modelos.py`: contiene las clases `Autor`, `Post` y `Blog`.
- `blog/operaciones.py`: funciones para listar posts, buscar por título y filtrar por tag. Las usan los métodos de la clase `Blog`.
- `blog/validaciones.py`: función para validar que cada post tenga datos correctos.

## Clases

- `Autor`: representa al autor de un post (nombre, bio, especialidad y redes sociales).
- `Post`: representa una publicación (id, título, contenido, autor, categoría, tags y estado). Su autor es un objeto `Autor`.
- `Blog`: guarda la lista de objetos `Post` y tiene los métodos para listar, buscar por título, filtrar por tag y crear posts.

## Cómo se guarda y se carga la información

JSON no puede guardar objetos, por eso se convierten a diccionarios:

- **Guardar (opción 6):** cada objeto `Post` se convierte a diccionario con el método `a_diccionario()` (que también convierte su `Autor`) y la lista se guarda en `posts.json`.
- **Cargar (al iniciar):** se lee `posts.json`, que devuelve diccionarios, y con `crear_post_desde_diccionario()` se vuelven a crear los objetos `Post` y `Autor`.

Si `posts.json` no existe, está vacío o tiene un formato inválido, el programa avisa y arranca con el blog vacío. Si un post del archivo está incompleto, avisa qué clave falta y no lo carga.

## Qué cambió respecto a la preentrega anterior

- Se agregó `blog/modelos.py` con las clases `Autor`, `Post` y `Blog`.
- Los posts ya no son diccionarios dentro del código: ahora son objetos y se guardan en `posts.json`.
- Las funciones de `operaciones.py` ahora trabajan con objetos y las usan los métodos de la clase `Blog`.
- `datos.py` ahora se encarga de cargar y guardar los posts en JSON.
- La validación ahora revisa objetos en lugar de diccionarios.
- Se agregaron las opciones "Crear nuevo post" y "Guardar posts en JSON" al menú.
- Todos los `input` se movieron a `menu.py`.
- Se agregó el archivo `.gitignore`.
