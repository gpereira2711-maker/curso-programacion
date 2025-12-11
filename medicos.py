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
        cursor.execute("SELECT * FROM medico")
        resultados = cursor.fetchall()
        
    except mysql.connector.Error as error:
        print("Error al leer los datos en Sistema: {error}")
        
    finally:
        if cursor is not None:
            cursor.close()
        if conexion.is_connected():
            conexion.close() # Cierra la conexion despues de la operacion.
                
    return resultados

# --- RUTA DE FLASK (Renderizado) ---

@app.route('/')
def listar_medicos():
    # 1. Obtener datos de la base de datos.
    datos_medicos = leer_registros()
    
    # 2. Renderizar la plantilla HTML, pasandole los datos.
    return render_template(
        'medicos.html', # nombre del archivo dentro de la carpeta de templates que se va a renderizar.
        medicos = datos_medicos,
        titulo="Lista de Medicos" # Aca se pueden declarar todas las variables fijas que necesiten.
    )

# --- INICIO DEL SERVIDOR ---
if __name__ == '__main__':
    # Asegurate de que tu servidor MySQL (XAMPP/WAMP) este corriendo.
    app.run(debug=True)