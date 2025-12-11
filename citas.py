from flask import Flask, render_template
from conexion import conectar_bd
import mysql.connector

app = Flask(__name__)

def leer_registros():
    conexion = conectar_bd()
    resultados = []
    
    if conexion is None:
        print("Error: no se pudo establecer conexion a la base de datos.")
        return resultados
    
    cursor = None
    try: 
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM cita INNER JOIN paciente ON cita.ID_paciente = paciente.ID INNER JOIN medico on cita.ID_medico = medico.ID")
        resultados = cursor.fetchall()
        
    except mysql.connector.Error as error:
        print("Error al leer los datos en Sistema: {error}")
        
    finally:
        if cursor is not None:
            cursor.close()
        if conexion.is_connected():
            conexion.close()              
    return resultados



@app.route('/')
def listar_citas():
    
    datos_citas = leer_registros()
    
    return render_template(
        'citas.html',
        citas = datos_citas,
        titulo="Lista de citas"
    )
if __name__ == '__main__':
    app.run(debug=True)
        