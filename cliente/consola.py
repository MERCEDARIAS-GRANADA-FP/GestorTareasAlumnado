from cliente.cliente_api import *
from csv_manager import exportar_alumnos_csv, importar_alumnos_csv, importar_tareas_csv, exportar_tareas_csv

def leer_entero(mensaje):
    while True:
        try:
            numero = int(mensaje)
            return numero
        except ValueError:
            print("---Error: Debes introducir un numero entero---")

def menu_principal():
    print("---Sistema de alumnado informático----")
    print("1. Gestion de alumnos")
    print("2. Gestion de tareas")
    print("0. Cerrar programa")
    print("-----------------------")

def menu_alumnos():
    print("---Gestion de alumnos----")
    print("1. Listar alumnado")
    print("2. Buscar alumno")
    print("3. Dar de alta un alumno")
    print("4. Borrar alumno")
    print("5. Importar CSV")
    print("6. Exportar CSV")
    print("0. Atrás")
    print("-----------------------")

def menu_tareas():
    print("---Gestion de tareas----")
    print("1. Listar tareas")
    print("2. Dar de alta una tarea")
    print("3. Modificar una tarea")
    print("4. Borrar una tarea")
    print("5. Importar CSV")
    print("6. Exportar CSV")
    print("0. Atrás")
    print("-----------------------")

def gestion_alumno():
    eleccion_alumno = ""
    while eleccion_alumno != "0":
        menu_alumnos()
        eleccion_alumno = input("Introduce una opción: ")
        if eleccion_alumno == "1":
            alumnos = mostrar_alumnos_cliente()
            if alumnos:
                for alumno in alumnos:
                    print(alumno)
            else:
                print("---No hay alumnos---")
        elif eleccion_alumno == "2":
            alumno = buscar_alumno()
            if alumno:
                for alumnoin in alumno:
                    print(alumnoin)
            else:
                print("---Alumno no encontrado---")
        elif eleccion_alumno == "3":
            if menu_alta_alumno():
                print("---Alumno creado con exito---")
            else:
                print("---Error al crear el alumno---")
        elif eleccion_alumno == "4":
            if menu_borrar_alumno():
                print("---Alumno borrado con exito---")
            else:
                print("---Error al borrar el alumno---")
        elif eleccion_alumno == "5":
            ruta = input("Introduce la direccion del csv: ")
            if importar_alumnos_csv(ruta):
                print("---CSV Importado con exito---")
            else:
                print("---Error al importar el alumno---")
        elif eleccion_alumno == "6":
            exportar_alumnos_csv()
        elif eleccion_alumno == "0":
            break
        else:
            print("Opción no valida")

def buscar_alumno():
    eleccion_buscar = ""
    while eleccion_buscar != "0":
        menu_buscar()
        eleccion_buscar = input("Introduce una opcion: ")
        if eleccion_buscar == "1":
            buscar_id = input("Introduce una ID: ")
            return buscar_alumno_por_id_cliente(buscar_id)
        elif eleccion_buscar == "2":
            nombre = input("Introduce un nombre: ")
            return buscar_alumno_por_nombre(nombre)

def menu_alta_alumno():
    nombre = input("Introduce un nombre: ")
    curso = input("Introduce el curso: ")
    return dar_alta_alumno_cliente(nombre, curso)

def menu_borrar_alumno():
    id = input("Introduce el ID: ")
    return borrar_alumno_cliente(id)

def menu_buscar():
    print("1. Buscar alumno por ID")
    print("2. Buscar alumno por nombre")
    print("0. Atrás")

def gestion_tareas():
    eleccion_tareas = ""
    while eleccion_tareas != "0":
        menu_tareas()
        eleccion_tareas = input("Introduce una opción: ")
        if eleccion_tareas == "1":
            menu_listar_tareas()
        elif eleccion_tareas == "2":
            if menu_alta_tarea():
                print("---Tarea creada---")
            else:
                print("---Error al crear la tarea---")
        elif eleccion_tareas == "3":
            if menu_modificar_tareas():
                print("---Tarea modificada---")
            else:
                print("---Error al modificar la tarea---")
        elif eleccion_tareas == "4":
            if menu_borrar_tareas():
                print("---Tarea borrada---")
            else:
                print("---Error al borrar la tarea---")
        elif eleccion_tareas == "5":
            archivo = input("Introduce la direccion del csv: ")
            if importar_tareas_csv(archivo):
                print("---Tareas importadada---")
            else:
                print("---Error al importar la tarea---")
        elif eleccion_tareas == "6":
            exportar_tareas_csv()
        elif eleccion_tareas == "0":
            break
        else:
            print("Opción no válida")

def menu_modificar_tareas():
    try:
        id_buscar = leer_entero(input("Introduce una ID de tarea: "))
    except ValueError:
        return
    estado = input("Introduce el estado de la tarea (pendiente, en_progreso, completada): ")
    return modificar_tarea_cliente(id_buscar, estado)

def menu_borrar_tareas():
    id_buscar = leer_entero(input("Introduce una ID de tarea: "))
    return borrar_tarea_cliente(id_buscar)

def menu_listar_tareas():
    print("1. Listar todas las tareas")
    print("2. Listar tareas por alumno")
    print("3. Listar tareas por estado")
    seleccion = input("Introduce una opcion: ")
    tareas = None
    if seleccion == "1":
        tareas = mostrar_tareas_cliente()
    elif seleccion == "2":
        id_alumno = leer_entero(input("Introduce la ID del alumno: "))
        tareas = mostrar_tareas_alumnos_cliente(id_alumno)
    elif seleccion == "3":
        estado = input("Introduce el estado a buscar (pendiente, en_progreso, completada): ")
        tareas = mostrar_tareas_estados_cliente(estado)
    if tareas:
        for tarea in tareas:
            print(tarea)
    else:
        print("---No hay tareas---")

def menu_alta_tarea():
    id_alumno = leer_entero(input("Introduce la ID del alumno: "))
    titulo = input("Introduce un titulo: ")
    descripcion = input("Introduce una descripción: ")
    fecha = input("Introduce la fecha: ")
    estado = input("Introduce el estado (pendiente, en_progreso, completada): ")
    return dar_alta_tarea_cliente(id_alumno, titulo, descripcion, fecha, estado)

eleccion = ""
while eleccion != "0":
    menu_principal()
    eleccion = input("Introduce una opción: ")
    if eleccion == "1":
        gestion_alumno()
    elif eleccion == "2":
        gestion_tareas()

