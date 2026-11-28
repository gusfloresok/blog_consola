# DATOS DEL BLOG

import json

from blog.modelos import Autor, Post

# tupla
estados_post = ("borrador", "publicado", "archivado")

# set
etiquetas_blog = {"Python", "Web", "Backend", "Python"}

# archivo donde se guardan los posts
ARCHIVO_POSTS = "posts.json"


# crea un autor desde un diccionario
def crear_autor_desde_diccionario(datos):
    return Autor(
        datos["nombre"],
        datos["bio"],
        datos["especialidad"],
        datos["redes_sociales"]
    )


# crea un post desde un diccionario
def crear_post_desde_diccionario(datos):
    autor = crear_autor_desde_diccionario(datos["autor"])
    return Post(
        datos["id"],
        datos["titulo"],
        datos["contenido"],
        autor,
        datos["categoria"],
        datos["tags"],
        datos["estado"]
    )


# carga los posts desde el archivo json y los retorna como objetos
def cargar_posts():
    try:
        with open(ARCHIVO_POSTS, "r", encoding="utf-8") as archivo:
            lista_diccionarios = json.load(archivo)
    except FileNotFoundError:
        print("No se encontró posts.json. El blog empieza vacío.")
        return []
    except json.JSONDecodeError:
        print("Error: posts.json está vacío o tiene un formato inválido. El blog empieza vacío.")
        return []

    posts = []
    for datos in lista_diccionarios:
        try:
            posts.append(crear_post_desde_diccionario(datos))
        except KeyError as error:
            print(f"Error: un post de posts.json está incompleto, falta la clave {error}. No se cargó.")

    return posts


# convierte los posts a diccionarios y los guarda en el archivo json
def guardar_posts(posts):
    lista_diccionarios = []
    for post in posts:
        lista_diccionarios.append(post.a_diccionario())

    try:
        with open(ARCHIVO_POSTS, "w", encoding="utf-8") as archivo:
            json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)
        print("Posts guardados correctamente en posts.json.")
    except TypeError:
        print("Error: no se pudo guardar, hay datos que no se convirtieron a diccionario.")
