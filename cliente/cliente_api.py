import requests

URL = "http://localhost:8000"

def mostrar_alumnos_cliente():
    try:
        alumnos = requests.get(URL + "/alumnos").json()
        return alumnos
    except:
        print("No se ha podido conectar al servidor")

def buscar_alumno_por_id_cliente(id_alumno):
    try:
        alumno = requests.get(URL + f"/alumnos/id/{id_alumno}")
        if alumno.status_code == 200:
            alumno = alumno.json()
            return alumno
        else:
            print(f"---Error: {alumno.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def buscar_alumno_por_nombre(nombre):
    try:
        alumnos = requests.get(URL + f"/alumnos/nombre/{nombre}")
        if alumnos.status_code == 200:
            alumnos = alumnos.json()
            return alumnos
        else:
            print(f"---Error: {alumnos.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def dar_alta_alumno_cliente(nombre, curso):
    try:
        respuesta = requests.post(URL + "/alumnos/", json={"nombre":nombre, "curso":curso})
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"---Error: {respuesta.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def borrar_alumno_cliente(id_alumno):
    try:
        respuesta = requests.delete(URL + f"/alumnos/{id_alumno}")
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"---Error: {respuesta.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def mostrar_tareas_cliente():
    try:
        tareas = requests.get(URL + "/tareas")
        if tareas.status_code == 200:
            tareas = tareas.json()
            return tareas
        else:
            print(f"---Error: {tareas.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def mostrar_tareas_alumnos_cliente(id_alumno):
    try:
        tareas = requests.get(URL + f"/tareas/id/{id_alumno}")
        if tareas.status_code == 200:
            tareas = tareas.json()
            return tareas
        else:
            print(f"---Error: {tareas.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def mostrar_tareas_estados_cliente(estado):
    try:
        tareas = requests.get(URL + f"/tareas/estado/{estado}")
        if tareas.status_code == 200:
            tareas = tareas.json()
            return tareas
        else:
            print(f"---Error: {tareas.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def dar_alta_tarea_cliente(id_alumno, titulo, descripcion, fecha, estado):
    try:
        respuesta = requests.post(URL + "/tareas/", json={"id_alumno":id_alumno, "titulo":titulo, "descripcion":descripcion, "fecha":fecha, "estado":estado})
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"---Error: {respuesta.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")

def modificar_tarea_cliente(id_tarea, estado):
    try:
        respuesta = requests.put(URL + f"/tareas/{id_tarea}/estado", json={"estado": estado})
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"---Error: {respuesta.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")
def borrar_tarea_cliente(id_tarea):
    try:
        respuesta = requests.delete(URL + f"/tareas/{id_tarea}")
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            print(f"---Error: {respuesta.text} ---")
            return None
    except:
        print("No se ha podido conectar al servidor")
