def mostrar_tareas(data):

    tareas = data["tasks"]

    print("=========== TASKFLOW ===========")
    print("ID | NOMBRE                     | ESTADO        | PRIORIDAD")
    print("------------------------------------------------------------")

    for tarea in tareas:

        id_tarea = tarea.get("id", "N/A")
        nombre = tarea.get("nombre", "Sin nombre")
        estado = tarea.get("estado", "pendiente")
        prioridad = tarea.get("prioridad", "media")

        print(f"{id_tarea:<2} | {nombre:<25} | {estado:<12} | {prioridad}")

    print("------------------------------------------------------------")