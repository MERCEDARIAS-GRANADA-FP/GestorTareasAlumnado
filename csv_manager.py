import csv
from datetime import datetime

from cliente.cliente_api import mostrar_alumnos_cliente, dar_alta_alumno_cliente, dar_alta_tarea_cliente, \
    mostrar_tareas_cliente


def importar_alumnos_csv(archivo):
    try:
        with open(archivo, newline='') as csvfile:
            lector = csv.reader(csvfile, delimiter=',', quotechar='|')
            try:
                next(lector)
            except StopIteration:
                print("El archivo CSV está vacío")
                return None
            for fila in lector:
                nombre = fila[0]
                curso = fila[1]
                dar_alta_alumno_cliente(nombre, curso)
            return True
    except FileNotFoundError:
        print("El archivo CSV no existe")

def exportar_alumnos_csv():
    ahora = datetime.now()
    archivo = ahora.strftime("%d-%m-%Y_%H-%M-%S") + "alumnos.csv"
    alumnos = mostrar_alumnos_cliente()
    campos = ["nombre", "curso"]
    with open(archivo, mode='w', newline='') as csvfile:
        escritor = csv.DictWriter(csvfile, fieldnames=campos)
        escritor.writeheader()
        for alumno in alumnos:
            fila = {"nombre": alumno[1], "curso": alumno[2]}
            escritor.writerow(fila)
        print(f"---Alumnos exportados en {archivo} ---")

def importar_tareas_csv(archivo):
    try:
        with open(archivo, newline='') as csvfile:
                lector = csv.reader(csvfile, delimiter=',', quotechar='|')
                try:
                    next(lector)
                except StopIteration:
                    print("El archivo CSV está vacío")
                    return None

                for fila in lector:
                    id_alumno = int(fila[0])
                    titulo = fila[1]
                    descripcion = fila[2]
                    fecha = fila[3]
                    estado = fila[4]
                    dar_alta_tarea_cliente(id_alumno, titulo, descripcion, fecha, estado)
                return True
    except FileNotFoundError:
        print("El archivo CSV no existe")

def exportar_tareas_csv():
    ahora = datetime.now()
    archivo = ahora.strftime("%d-%m-%Y_%H-%M-%S") + "tareas.csv"
    tareas = mostrar_tareas_cliente()
    campos = ["id_alumno", "titulo", "descripcion", "fecha", "estado"]
    with open(archivo, mode='w', newline='') as csvfile:
        escritor = csv.DictWriter(csvfile, fieldnames=campos)
        escritor.writeheader()
        for tarea in tareas:
            fila = {"id_alumno":tarea[1], "titulo":tarea[2], "descripcion":tarea[3], "fecha":tarea[4], "estado":tarea[5]}
            escritor.writerow(fila)
        print(f"---Tareas exportadas en {archivo} ---")