from conexion import conectar_bd
import mysql.connector

def agregar_registro(conexion, Nombre, Apellido, Direccion, Telefono, Cedula, Fecha_de_Ingreso, Correo):
    if Nombre:
        Nombre = input("Nombre: ")
    if Apellido:
        Apellido = input("Apellido: ")
    if Direccion:
        Direccion = input("Direccion: ")
    if Telefono:
        Telefono = input("Telefono: ")
    if Cedula:
        Cedula = input("Cedula: ")
    if Fecha_de_Ingreso:
        Fecha_de_Ingreso = input("Fecha de ingreso (YYYY-MM-DD): ")
    if Correo:
        Correo = input("Correo: ")

    cursor = conexion.cursor()
    sql = "INSERT INTO medico (Nombre, Apellido, Direccion, Telefono, Cedula, Fecha_de_Ingreso, Correo) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    valores = (Nombre, Apellido, Direccion, Telefono, Cedula, Fecha_de_Ingreso, Correo)
    try:
        cursor.execute(sql, valores)
        conexion.commit()
        print("Tus datos se han ingresado con exito.")
    except mysql.connector.Error as error:
        print(f"Error al ingresar el registro: {error}")
    finally:
        cursor.close()


def leer_registros(conexion):
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT * FROM medico")
        resultados = cursor.fetchall()
        for medico in resultados:
            print(medico)
    except mysql.connector.Error as error:
        print(f"Error al leer los registros: {error}")
    finally:
        cursor.close()


def actualizar_registro(conexion, ID, Direccion):
    while ID :
        try:
            ID = int(input("ID a actualizar: "))
        except ValueError:
            print("ID invalido. Debe ser un numero entero.")

    if Direccion:
        Direccion = input("Nuevo telefono: ")

    cursor = conexion.cursor()
    try:
        sql = "UPDATE medico SET Telefono = %s WHERE ID = %s"
        valores = (Direccion, ID)
        cursor.execute(sql, valores)
        conexion.commit()
        if cursor.rowcount:
            print("Tus datos se actualizaron con exito.")
        else:
            print("No se encontro ningun registro con ese ID.")
    except mysql.connector.Error as error:
        print(f"Error al actualizar el registro: {error}")
    finally:
        cursor.close()


def eliminar_registro(conexion, ID):
    while ID :
        try:
            ID = int(input("ID a eliminar: "))
        except ValueError:
            print("ID invalido. Debe ser un numero entero.")

    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM medico WHERE ID = %s"
        valores = (ID,)
        cursor.execute(sql, valores)
        conexion.commit()
        if cursor.rowcount:
            print("Tus datos se eliminaron con exito.")
        else:
            print("No se encontro ningun registro con ese ID.")
    except mysql.connector.Error as error:
        print(f"Error al eliminar el registro: {error}")
    finally:
        cursor.close()

conexion = conectar_bd()

def app():
    try:
        while True:
            print("\n- MENU PRINCIPAL -")
            print("1. Agregar doctor al registro")
            print("2. Eliminar doctor del registro")
            print("3. Mostrar doctores del registro")
            print("4. Actualizar dato del doctor")
            print("5. Salir")

            opcion = input("Seleccione una opcion: ")

            if opcion == '1':
                agregar_registro(conexion)
                
            elif opcion == '2':
                eliminar_registro(conexion)
            
            elif opcion == '3':
                leer_registros(conexion)
                
            elif opcion == '4':
                actualizar_registro(conexion)
            
            elif opcion == '5':
            
                break
            else:
                print("Error: Opcion no valida. Por favor, selecciona una opcion del 1 al 5.")
    finally:
        conexion.close()

app()