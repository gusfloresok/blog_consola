# CLASES DEL BLOG

from blog import operaciones


# clase autor
class Autor:
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    # convierte el autor a diccionario
    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }


# clase post
class Post:
    def __init__(self, id, titulo, contenido, autor, categoria, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.categoria = categoria
        self.tags = tags
        self.estado = estado

    # convierte el post a diccionario
    def a_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "categoria": self.categoria,
            "tags": self.tags,
            "estado": self.estado
        }


# clase blog
class Blog:
    def __init__(self, posts):
        self.posts = posts

    # Opción 1: muestra todos los posts
    def listar_posts(self):
        operaciones.listar_posts(self.posts)

    # Opción 2: retorna los posts cuyo título contiene el término
    def buscar_por_titulo(self, termino):
        return operaciones.buscar_por_titulo(self.posts, termino)

    # Opción 3: retorna los posts que tienen el tag buscado
    def filtrar_por_tag(self, tag):
        return operaciones.filtrar_por_tag(self.posts, tag)

    # Opción 4: crea un post nuevo y lo agrega al blog
    def crear_post(self, titulo, contenido, autor, categoria, tags, estado):
        nuevo_id = len(self.posts) + 1
        nuevo_post = Post(nuevo_id, titulo, contenido, autor, categoria, tags, estado)
        self.posts.append(nuevo_post)
        return nuevo_post
