# ARCHIVO PRINCIPAL DEL BLOG

from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu, pedir_busqueda, pedir_tag, pedir_datos_post
from blog.modelos import Autor, Blog
from blog.validaciones import validar_post


if __name__ == "__main__":

    # se cargan los posts del json y se crea el blog
    blog = Blog(cargar_posts())

    # bucle
    while True:
        opcion = mostrar_menu()

        # Opción 1 mostrar todos los posts
        if opcion == 1:
            blog.listar_posts()

        # Opción 2 buscar posts por título
        elif opcion == 2:
            busqueda = pedir_busqueda()

            if busqueda == "":
                print("Error: la búsqueda no puede estar vacía.")
            else:
                resultados = blog.buscar_por_titulo(busqueda)

                if not resultados:
                    print("No se encontraron posts con ese título.")
                else:
                    print("\nResultados encontrados:")
                    for post in resultados:
                        print(f"- {post.titulo}")

        # Opción 3 filtrar posts por tag
        elif opcion == 3:
            tag_buscado = pedir_tag()

            if tag_buscado == "":
                print("Error: el tag no puede estar vacío.")
            else:
                resultados = blog.filtrar_por_tag(tag_buscado)

                if not resultados:
                    print("No se encontraron posts con ese tag.")
                else:
                    print(f"\nPosts con el tag {tag_buscado}:")
                    for post in resultados:
                        print(f"- {post.titulo}")

        # Opción 4 crear un nuevo post
        elif opcion == 4:
            titulo, contenido, nombre_autor, categoria, tags_texto, estado = pedir_datos_post()

            if titulo == "" or contenido == "" or nombre_autor == "" or categoria == "" or tags_texto == "" or estado == "":
                print("Error: ningún campo puede estar vacío. El post no se creó.")
            else:
                tags = []
                for tag in tags_texto.split(","):
                    if tag.strip() != "":
                        tags.append(tag.strip())

                autor = Autor(nombre_autor, "", "", [])
                nuevo_post = blog.crear_post(titulo, contenido, autor, categoria, tags, estado)
                print(f"Post '{nuevo_post.titulo}' creado correctamente.")

        # Opción 5 validar posts
        elif opcion == 5:
            print("\nValidación de posts:")
            for numero, post in enumerate(blog.posts, start=1):
                es_valido, mensaje = validar_post(post)
                if es_valido:
                    print(f"Post {numero}: válido")
                else:
                    print(f"Post {numero}: error - {mensaje}")

        # Opción 6 guardar posts en json
        elif opcion == 6:
            guardar_posts(blog.posts)

        # Opción 7 salir
        elif opcion == 7:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        # otra opción es inválida
        elif opcion is not None:
            print("Opción inválida, intenta de nuevo")
