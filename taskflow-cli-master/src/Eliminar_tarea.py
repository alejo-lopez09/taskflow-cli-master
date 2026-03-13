import json
import os

def eliminar_tarea(data):

    tareas = data["tasks"]

    if not tareas:
        print("No hay tareas para eliminar.")
        return

    print("\nLISTA DE TAREAS")
    for tarea in tareas:
        print(f'{tarea["id"]} - {tarea["nombre"]}')

    try:
        task_id = int(input("\nIngrese el ID de la tarea a eliminar: "))
    except ValueError:
        print("ID inválido")
        return

    for tarea in tareas:
        if tarea["id"] == task_id:
            tareas.remove(tarea)

            ruta_json = os.path.join(os.path.dirname(__file__), "..", "data", "daticos.json")

            with open(ruta_json, "w", encoding="utf-8") as archivo:
                json.dump(data, archivo, indent=4, ensure_ascii=False)

            print("Tarea eliminada correctamente")
            return

    print("No se encontró la tarea")