from conexion import conectar_bd
import mysql.connector

def agregar_registro(conexion):

    Nombre = input("Nombre: ")
    Apellido = input("Apellido: ")
    Direccion = input("Direccion: ")
    Telefono = input("Telefono: ")
    Cedula = input("Cedula: ")
    Fecha_de_Ingreso = input("Fecha de ingreso (YYYY-MM-DD): ")
    Correo = input("Correo: ")

    cursor = conexion.cursor()
    sql = "INSERT INTO medico (Nombre, Apellido, Direccion, Telefono, Cedula, Fecha_de_Ingreso, Correo) VALUES (%s, %s, %s, %s, %s, %s, %s)"
    valores = (Nombre, Apellido, Direccion, Telefono, Cedula, Fecha_de_Ingreso, Correo)
    
    try:
        cursor.execute(sql, valores)
        conexion.commit()
        print("Tus datos se han ingresado con éxito.")
    except mysql.connector.Error as error:
        print(f"Error al ingresar el registro: {error}")
    finally:
        cursor.close()


def leer_registros(conexion):
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT c.*, p.*, m.* FROM `cita` c INNER JOIN paciente p ON c.ID_paciente = p.ID INNER JOIN medico m ON c.ID_medico = m.ID WHERE c.ID_paciente = 1;")
        resultados = cursor.fetchall()
        for medico in resultados:
            print(medico)        
    except mysql.connector.Error as error:
        print(f"Error al los registros: {error}")
    finally:
        cursor.close()


def actualizar_registro(conexion):
    
    ID_actualizar = None
    while ID_actualizar is None:
        try:
            ID_input = input("ID del registro a actualizar (Teléfono): ")
            ID_actualizar = int(ID_input)
        except ValueError:
            print("ID inválido. Debe ser un número entero.")
            ID_actualizar = None

    Nuevo_Telefono = input("Nuevo Telefono: ")

    cursor = conexion.cursor()
    try:
        sql = "UPDATE medico SET Telefono = %s WHERE ID = %s"
        valores = (Nuevo_Telefono, ID_actualizar)
        cursor.execute(sql, valores)
        conexion.commit()
        
        if cursor.rowcount:
            print("Tus datos se actualizaron con éxito.")
        else:
            print(f"No se encontró ningún registro con el ID {ID_actualizar}.")
    except mysql.connector.Error as error:
        print(f"Error al actualizar el registro: {error}")
    finally:
        cursor.close()


def eliminar_registro(conexion):
    
    ID_eliminar = None
    while ID_eliminar is None:
        try:
            ID_input = input("ID del registro a eliminar: ")
            ID_eliminar = int(ID_input)
        except ValueError:
            print("❗ ID inválido. Debe ser un número entero.")
            ID_eliminar = None

    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM medico WHERE ID = %s"
        valores = (ID_eliminar,)
        cursor.execute(sql, valores)
        conexion.commit()
        
        if cursor.rowcount:
            print("Tus datos se eliminaron con éxito.")
        else:
            print(f"No se encontró ningún registro con el ID {ID_eliminar}.")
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
            print("4. Actualizar dato del doctor (Teléfono)")
            print("5. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                agregar_registro(conexion)
                
            elif opcion == '2':
                eliminar_registro(conexion)
                
            elif opcion == '3':
                leer_registros(conexion)
                
            elif opcion == '4':
                actualizar_registro(conexion)
                
            elif opcion == '5':
                print("Saliendo de la aplicación. ¡Hasta pronto!")
                break
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
            print("Conexión a la base de datos cerrada.")
app()








