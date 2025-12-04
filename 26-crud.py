from conexion import conectar_bd
import mysql.connector

def crear_registro(conexion, Nombre, Apellido, Direccion, Telefono, Codigo_postal, Fecha_de_nacimiento, Cedula, Correo):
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
        
def actualizar_registro(conexion,id_paciente, Nombre):
    cursor=conexion.cursor()
    try:
        sql= "UPDATE paciente SET nombre = %s WHERE ID=%s"
        valores = (Nombre, id_paciente)
        cursor.execute(sql,valores)
        conexion.commit()
        print("Tus datos se actualizaron con éxito.")
    except mysql.connector.Error as error:
        print(f"Error al actualizar el registro: {error}")
    finally:
        cursor.close()
        
def eliminar_registro(conexion, ID):
    try:
        cursor=conexion.cursor()
        sql="DELETE FROM paciente WHERE ID= %s"
        valores = (ID,)
        cursor.execute(sql, valores)
        conexion.commit()
        print("tus datos han sido eliminados con exito.")
    except mysql.connector.Error as error:
        print(f"Error al eliminar el registro: {error}")
    finally:
        cursor.close()

conexion = conectar_bd()

if conexion:
    eliminar_registro(conexion, 6)
#   actualizar_registro(conexion, 6,"Juan")
#   leer_registros(conexion)
#   crear_registro(conexion, "Gabriel", "Pereira", "La Morita", "0414-5980155", "1012","27-11-2004", "30743480", "avillamizar779@gmail.com")
    conexion.close()
