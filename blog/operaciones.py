# OPERACIONES DEL BLOG

# Opción 1: muestra todos los posts
def listar_posts(lista):
    print("\nPosts disponibles:")
    for post in lista:
        print(f"- {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")


# Opción 2: retorna los posts cuyo título contiene el término
def buscar_por_titulo(lista, termino):
    resultados = []

    for post in lista:
        if termino.lower() in post.titulo.lower():
            resultados.append(post)

    return resultados


# Opción 3: retorna los posts que tienen el tag buscado
def filtrar_por_tag(lista, tag):
    resultados = []

    for post in lista:
        # solo recorremos los tags si realmente son una lista
        if isinstance(post.tags, list):
            for etiqueta in post.tags:
                if etiqueta.lower() == tag.lower():
                    resultados.append(post)

    return resultados
