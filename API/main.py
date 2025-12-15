# este archivo controla la API
from fastapi import FastAPI, HTTPException

from API.crud import *
from models import Alumno, Tarea, Estado

app = FastAPI()

@app.get("/alumnos/")
def obtener_alumnos_api():
    return listar_alumnos_crud()


@app.get("/alumnos/id/{id}")
def obtener_alumno_por_id_api(id: int):
    alumno = buscar_alumno_por_id_crud(id)
    if not alumno:
        raise HTTPException(status_code=404,detail="Alumno no encontrado")
    return alumno

@app.get("/alumnos/nombre/{nombre}")
def obtener_alumno_por_nombre_api(nombre: str):
    alumno = buscar_alumno_por_nombre_crud(nombre)
    if not alumno:
        raise HTTPException(status_code=404,detail="Alumno no encontrado")
    return alumno

@app.post("/alumnos/")
def alta_alumno_api(alumno: Alumno):
    id_nuevo = dar_alta_alumno_crud(alumno.nombre, alumno.curso)
    return {"mensaje": "Alumno creado ", "id":id_nuevo}

@app.delete("/alumnos/{id}")
def eliminar_alumno_api(id: int):
    alumno = buscar_alumno_por_id_crud(id)
    if not alumno:
        raise HTTPException(status_code=404,detail="Alumno no encontrado")
    else:
        eliminar_alumno_crud(alumno[0])
    return {"mensaje": "Alumno eliminado ", "id":alumno[0]}

@app.get("/tareas/")
def obtener_tareas_api():
    return listar_tareas_crud()

@app.get("/tareas/id/{id_alumno}")
def obtener_tareas_por_id_api(id_alumno: int):
    return listar_tareas_alumnos_crud(id_alumno)

@app.get("/tareas/estado/{estado}")
def obtener_tareas_estado_api(estado: str):
    return listar_tareas_estados_crud(estado)

@app.post("/tareas/")
def alta_tarea_api(tarea: Tarea):
    id_nuevo = dar_alta_tarea_crud(tarea.id_alumno, tarea.titulo, tarea.descripcion, tarea.fecha, tarea.estado)
    return {"mensaje": "Tarea creada", "id":id_nuevo}

@app.put("/tareas/{id}/estado")
def modificar_estado_tarea_api(id: int, estado: Estado):
    resultado = actualizar_estado_tarea_crud(id, estado.estado)
    if not resultado:
        raise HTTPException(status_code=404,detail="Tarea no encontrado")
    return {"mensaje": "Tarea modificada "}

@app.delete("/tareas/{id}")
def eliminar_tarea_api(id: int):
    respuesta = borrar_tarea_crud(id)
    if not respuesta:
        raise HTTPException(status_code=404, detail="Tarea no encontrado")
    else:
        return {"mensaje": "Tarea eliminada"}