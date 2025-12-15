# este fichero permite conectarse rápidamente a la base de datos
import sqlite3

def get_conexion():
    try:
        conexion = sqlite3.connect('datos.db', timeout=10, check_same_thread=False)
        return conexion
    except:
        print("No se ha podido conectar con la base de datos")
        return None
