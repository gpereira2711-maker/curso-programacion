from flask import flask, render_template
from conexion import conectar_bd
import mysql.connector

app = flask(__name__)

def agregar_registro(conexion):

    Nombre = input("Nombre: ")
    Apellido = input("Apellido: ")
    Direccion = input("Direccion: ")
    Telefono = input("Telefono: ")
    Codigo_postal = input("Codigo postal: ")
    Fecha_de_nacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ")
    Cedula = input("Cedula: ")
    Correo = input("Correo: ")

    cursor = conexion.cursor()
    sql = "INSERT INTO paciente (Nombre, Apellido, Direccion, Telefono, Codigo_postal, Fecha_de_nacimiento, Cedula, Correo) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
    valores = (Nombre, Apellido, Direccion, Telefono, Codigo_postal, Fecha_de_nacimiento, Cedula, Correo)
    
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
        cursor.execute("SELECT * FROM paciente")
        resultados = cursor.fetchall()
        for paciente in resultados:
            print(paciente)        
    except mysql.connector.Error as error:
        print(f"Error al leer los registros: {error}")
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
        sql = "UPDATE paciente SET Telefono = %s WHERE ID = %s"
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
            print("ID inválido. Debe ser un número entero.")
            ID_eliminar = None

    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM paciente WHERE ID = %s"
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
            print("1. Agregar paciente al registro")
            print("2. Eliminar paciente del registro")
            print("3. Mostrar pacientes del registro")
            print("4. Actualizar datos del paciente (Teléfono)")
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
                break
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
            print("Conexión a la base de datos cerrada.")
app()