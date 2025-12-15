from datetime import date

from pydantic import BaseModel

class Alumno(BaseModel):
    nombre: str
    curso: str

class Tarea(BaseModel):
    id_alumno: int
    titulo: str
    descripcion: str
    fecha: date
    estado: str

class Estado(BaseModel):
    estado: str