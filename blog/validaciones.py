# VALIDACIONES DEL BLOG

from blog.datos import estados_post
from blog.modelos import Autor, Post


# Opción 5: revisa si un post está bien armado
# Retorna True/False y un mensaje
def validar_post(post):
    if not isinstance(post, Post):
        return False, "no es un objeto Post"

    if not isinstance(post.titulo, str) or post.titulo.strip() == "":
        return False, "el título está vacío"

    if not isinstance(post.contenido, str) or post.contenido.strip() == "":
        return False, "el contenido está vacío"

    if not isinstance(post.autor, Autor):
        return False, "el autor no es un objeto Autor"

    if not isinstance(post.autor.nombre, str) or post.autor.nombre.strip() == "":
        return False, "el autor no tiene nombre"

    if not isinstance(post.tags, list):
        return False, "los tags no son una lista"

    if post.estado not in estados_post:
        return False, f'el estado "{post.estado}" no es válido'

    return True, "válido"
