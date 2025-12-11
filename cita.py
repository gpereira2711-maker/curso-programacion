from conexion import conectar_bd
import mysql.connector

def agregar_cita(conexion):

    try:
        id_paciente = int(input("Ingrese ID del Paciente: "))
        id_especialidad = int(input("Ingrese ID del especialidad: "))
        id_medico = int(input("Ingrese ID del medico: "))
        fecha = input("Ingrese Fecha (YYYY-MM-DD): ")
        hora = input("Ingrese Hora (HH:MM): ")
    except ValueError:
        print("\nEntrada no válida. Asegúrese de ingresar números para los IDs.")
        return

    consulta = "INSERT INTO cita (id_paciente, id_especialidad, id_medico, fecha, hora) VALUES (%s, %s, %s, %s, %s)"
    valores = (id_paciente, id_especialidad, id_medico, fecha, hora)
    cursor = conexion.cursor()
    try:
        cursor.execute(consulta, valores)
        conexion.commit()
        print("\nCita agregada exitosamente.")
        
    except mysql.connector.IntegrityError as error:
        print(f"\nError de integridad al insertar: {error}")
        print("Verifique que los IDs de Paciente, Médico y Servicio sean válidos.")
    except mysql.connector.Error as error:
        print(f"\nError general de MySQL: {error}")      
    finally:
        cursor.close()
        
        
def leer_registros(conexion):
    cursor = conexion.cursor()
    try:
        cursor.execute("SELECT * FROM cita INNER JOIN paciente ON cita.ID_paciente = paciente.ID INNER JOIN medico on cita.ID_medico = medico.ID")
        resultados = cursor.fetchall()
        for cita in resultados:
            print(cita)        
    except mysql.connector.Error as error:
        print(f"Error al leer los registros: {error}")
    finally:
        cursor.close()
        
def eliminar_cita(conexion):
    print('Eliminando citas del menú:', conexion)
    while True:
        cita_eliminar = input('Ingresa el título del libro a eliminar (o "X" para salir): ')
        if cita_eliminar.lower() == 'x':
            break
        for cita in cita[conexion]:
            if cita['titulo'] == cita_eliminar:
                biblioteca[biblio_nombre].remove(cita)
                print('cita eliminado:', cita)
                break
        else:
            print('El libro no se encuentra en la biblioteca.')
        
conexion = conectar_bd()
        
def app():
    
    try:
        while True:
            print("1. Mostrar citas")
            print("2. Agregar cita")
            print("23. eliminar cita")
            print("3. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == '1':
                leer_registros(conexion)
            elif opcion == '2':
                agregar_cita(conexion)
            elif opcion == '3':
                eliminar_cita(conexion)
            elif opcion == '4':
                break
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
            print("Conexión a la base de datos cerrada.")
app()