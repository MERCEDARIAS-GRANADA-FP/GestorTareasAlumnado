from API.conectarse import get_conexion

with get_conexion() as conexion:
    cursor = conexion.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alumnos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            curso TEXT NOT NULL
        )'''
    )
    conexion.commit()
    cursor.execute('''
       CREATE TABLE IF NOT EXISTS tareas
       (
           id     INTEGER PRIMARY KEY AUTOINCREMENT,
           id_alumno INTEGER FOREIGNKEY REFERENCES alumnos(id) NOT NULL,
           titulo TEXT NOT NULL,
           descripcion TEXT NOT NULL,
           fecha_entrega DATE NOT NULL,
           estado TEXT NOT NULL
       )'''
    )
    conexion.commit()
    conexion.close()