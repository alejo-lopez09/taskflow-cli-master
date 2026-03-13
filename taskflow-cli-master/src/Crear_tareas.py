import json
import os

def crear_tarea(data):

    print("CREAR TAREA")

    numero = int(input("Escribe tu ID: "))
    nombre = input("Nombre de la tarea: ")
    descripcion = input("Descripcion de la tarea: ")

    print("Estado: 1.En Proceso | 2.Pendiente | 3.Terminado")
    opcionEstado = input("Elija una opcion: ")
    estados = {"1": "en progreso", "2": "pendiente", "3": "completada"}
    estado_final = estados.get(opcionEstado, "pendiente")

    print("Prioridad: 1.Alta | 2.Media | 3.Baja")
    opcion = input("Elija una opcion (1-3): ")
    prioridades = {"1": "alta", "2": "media", "3": "baja"}
    prioridad_final = prioridades.get(opcion, "media")

    fecha_creacion = input("Escribe Fecha de Inicio: ")
    fecha_limite = input("Escribe la Fecha Limite: ")
    asignado = input("Nombre del Responsable: ")

    nueva_tarea = {
        "id": numero,
        "nombre": nombre,
        "descripcion": descripcion,
        "estado": estado_final,
        "prioridad": prioridad_final,
        "fecha_creacion": fecha_creacion,
        "fecha_limite": fecha_limite,
        "asignado_a": asignado
    }

    data["tasks"].append(nueva_tarea)

    # ruta al json
    ruta_json = os.path.join(os.path.dirname(__file__), "..", "data", "daticos.json")

    # guardar cambios
    with open(ruta_json, "w", encoding="utf-8") as archivo:
        json.dump(data, archivo, indent=4, ensure_ascii=False)

    print(f"Tarea '{nombre}' guardada correctamente")

