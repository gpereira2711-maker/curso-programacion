biblioteca = {}

def crear_biblio():
    nombre_biblio = input('Cómo deseas nombrar tu biblioteca:\n')
    biblioteca[nombre_biblio] = []
    return nombre_biblio

def agregar_libro(biblio_nombre):
    print('Agregando un libro a la biblioteca', biblio_nombre)
    
    libro = input('Ingresa el título del libro: ')  
    autor = input('Ingresa el autor del libro: ') 
    año = input('Ingresa el año de publicación: ')  
    
    libro_info = {
        'titulo': libro,  
        'autor': autor,   
        'año': año        
    }
    
    biblioteca[biblio_nombre].append(libro_info) 
    print('Libro agregado:', libro_info)

def eliminar_libros(biblio_nombre):
    print('Eliminando libros del menú:', biblio_nombre)
    while True:
        libro_eliminar = input('Ingresa el título del libro a eliminar (o "X" para salir): ')
        if libro_eliminar.lower() == 'x':
            break
        for libro in biblioteca[biblio_nombre]:
            if libro['titulo'] == libro_eliminar:
                biblioteca[biblio_nombre].remove(libro)
                print('Libro eliminado:', libro)
                break
        else:
            print('El libro no se encuentra en la biblioteca.')

def mostrar_biblios():
    if not biblioteca:
        print("No hay bibliotecas creadas.")
    else:
        for nombre_biblio, libros in biblioteca.items():
            print(f"Biblioteca: {nombre_biblio}")
            for libro in libros:
                print(f"- Título: {libro['titulo']}, Autor: {libro['autor']}, Año: {libro['año']}")  # Muestra título, autor y año

def app():
    while True:
        print("1. Crear una nueva biblioteca")
        print("2. Agregar un libro a la biblioteca")
        print("3. Eliminar libros de un menú")
        print("4. Mostrar todos los libros")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            crear_biblio()
        elif opcion == '2':
            nombre_biblio = input("¿A qué biblioteca deseas agregar un libro? ")
            if nombre_biblio in biblioteca:
                agregar_libro(nombre_biblio)
            else:
                print("La biblioteca no existe.")
        elif opcion == '3':
            nombre_biblio = input("¿De qué biblioteca deseas eliminar libros? ")
            if nombre_biblio in biblioteca:
                eliminar_libros(nombre_biblio)
            else:
                print("La biblioteca no existe.")
        elif opcion == '4':
            mostrar_biblios()
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")
            
app()