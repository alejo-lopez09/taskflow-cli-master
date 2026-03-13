import json

def cambiar_estado_tarea(data):

    tareas = data["tasks"]

    if not tareas:
        print("No hay tareas registradas.")
        return

    print("\nLista de tareas:")
    for tarea in tareas:
        id_tarea = tarea.get("id", "N/A")
        nombre = tarea.get("nombre", "Sin nombre")
        estado = tarea.get("estado", "pendiente")

        print(f"{id_tarea}. {nombre} [{estado}]")

    try:
        tarea_id = int(input("\nIngrese el ID de la tarea: "))
    except ValueError:
        print("Entrada inválida.")
        return

    for tarea in tareas:
        if tarea.get("id") == tarea_id:

            print("\nEstados disponibles:")
            print("1. Pendiente")
            print("2. En progreso")
            print("3. Completada")

            opcion = input("Seleccione el nuevo estado: ")

            if opcion == "1":
                tarea["estado"] = "pendiente"
            elif opcion == "2":
                tarea["estado"] = "en progreso"
            elif opcion == "3":
                tarea["estado"] = "completada"
            else:
                print("Opción inválida.")
                return

            print("Estado actualizado correctamente.")
            return

    print("Tarea no encontrada.")