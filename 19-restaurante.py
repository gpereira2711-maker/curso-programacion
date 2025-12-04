menu = {}

def crear_menu():
    nombre_menu = input('Cómo deseas nombrar tu menu:\n')
    menu[nombre_menu] = []
    return nombre_menu

def agregar_platos(menu_nombre):
    print('Agregando platos al menu', menu_nombre)
    while True:
        plato = input('Ingresa el nombre del plato que desea agregar (o "X" para salir): ')
        if plato.lower() == 'x':
            break
        menu[menu_nombre].append(plato) #METODO QUE AGREGA UNA CANCION A LA PLAYLIST 
        print('Plato agregado:', plato)
        
def eliminar_platos(menu_nombre):
    print('Eliminando platos del menu: ', menu_nombre)
    while True:
        plato_eliminar = input ('Ingresa el nombre de el plato a eliminar (o "X" para salir): ')
        if plato_eliminar.lower() == 'x':
            break
        if plato_eliminar in menu[menu_nombre]:
            menu[menu_nombre].remove(plato_eliminar)
            print('Plato eliminada:', plato_eliminar)
        else:
            print('El plato no se encuentra en el menu.')
            
def mostrar_menus():
    if not menu:
        print("No hay menus creados.")   
    else:
        for nombre_menu, platos in menu.items():
            print(f"menu: {nombre_menu}")
            for plato in platos:
                print(f"- {plato}")

def app():
    while True:
        print("1. Crear un nuevo menu")
        print("2. Agregar platos al menu")
        print("3. Eliminar platos a un menu")
        print("4. Mostrar todas los menus")
        print("5. salir")
        
        opcion = input("Selecione una opción: ")
        
        if opcion == '1':
            nombre_menu = crear_menu()
            agregar_platos(nombre_menu)
        elif opcion == '2':
            nombre_menu = input("A que menu deseas agregar platos? ")
            if nombre_menu in menu:
                agregar_platos(nombre_menu)
            else:
                print("el menu no existe.")
        elif opcion == '3':
            nombre_menu = input("De qué menu deseas eliminar platos? ")
            if nombre_menu in menu:
                eliminar_platos(nombre_menu)
            else:
                print("el menu no existe.")
        elif opcion == '4':
            mostrar_menus()
        elif opcion == '5':
            break
        else:
            print("Opción inválida.")
            
app()