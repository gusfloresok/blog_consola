# MENÚ DEL BLOG

# Muestra el menú y retorna la opción elegida
def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")

    try:
        opcion = int(input("Elegí una opción: "))
    except ValueError:
        print("Error: tenés que ingresar un número.")
        return None

    return opcion


# Pide el texto a buscar y lo retorna
def pedir_busqueda():
    return input("Buscar por titulo: ").strip()


# Pide el tag a filtrar y lo retorna
def pedir_tag():
    return input("Ingresá un tag: ").strip()


# Pide los datos de un post nuevo y los retorna
def pedir_datos_post():
    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()
    nombre_autor = input("Nombre del autor: ").strip()
    categoria = input("Categoría: ").strip()
    tags_texto = input("Tags (separados por coma): ").strip()
    estado = input("Estado (borrador, publicado, archivado): ").strip().lower()

    return titulo, contenido, nombre_autor, categoria, tags_texto, estado
