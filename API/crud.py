import sqlite3

from API.conectarse import get_conexion

def listar_alumnos_crud():
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM alumnos")
        alumnos = cursor.fetchall()
        return alumnos

def buscar_alumno_por_id_crud(id_alumno):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM alumnos WHERE id = ?", (id_alumno,))
        alumno = cursor.fetchone()
        return alumno

def buscar_alumno_por_nombre_crud(nombre):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM alumnos WHERE nombre = ?", (nombre,))
        alumno = cursor.fetchall()
        return alumno

def dar_alta_alumno_crud(nombre, curso):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO alumnos(nombre,curso) VALUES (?, ?)", (nombre, curso))
        conexion.commit()
        return cursor.lastrowid

def eliminar_alumno_crud(id_alumno):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM alumnos WHERE id = ?", (id_alumno,))
        conexion.commit()
        return cursor.rowcount

def listar_tareas_crud():
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM tareas")
        tareas = cursor.fetchall()
        return tareas

def listar_tareas_alumnos_crud(id_alumno):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM tareas WHERE id_alumno = ?", (id_alumno,))
        tareas = cursor.fetchall()
        return tareas

def listar_tareas_estados_crud(estado):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM tareas WHERE estado = ?", (estado,))
        tareas = cursor.fetchall()
        return tareas

def dar_alta_tarea_crud(id_alumno, titulo, descripcion, fecha, estado):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        try:
            cursor.execute("INSERT INTO tareas(id_alumno, titulo, descripcion, fecha_entrega, estado) VALUES (?, ?, ?, ?, ?)", (id_alumno, titulo, descripcion, fecha, estado))
            conexion.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            print("---Error: Has asignado una tarea a un usuario que no existe---")
            return None


def actualizar_estado_tarea_crud(id_tarea, estado):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("UPDATE tareas SET estado = ? WHERE id = ?", (estado, id_tarea))
        conexion.commit()
        return cursor.rowcount

def borrar_tarea_crud(id_tarea):
    with get_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM tareas WHERE id = ?", (id_tarea,))
        conexion.commit()
        return cursor.rowcount