# Aqui va el codigo en su forma completa, el menu, que llame a las funciones y que lea los comandos

import json
from Crear_tareas import crear_tarea
from listar_tareas import mostrar_tareas
from Marcar_tareas_completadas import cambiar_estado_tarea
from Eliminar_tarea import eliminar_tarea


with open("data/daticos.json", "r", encoding="utf-8") as file:
    data = json.load(file)




booleanito=True
while booleanito==True: 
    print("===========================")
    print("===Bienvenido al menu de tareas")
    print("===========================")
    print("===Opciones===")
    print("1. Crear tarea")
    print("2. Listar tareas")
    print("3. Cambiar estado de las tareas")
    print("4. Eliminar tareas")
    print("5. Salir")
    opcion=int(input("Seleccione una opcion:  "))
    if opcion == 1:
        crear_tarea(data)

    elif opcion==2:
        mostrar_tareas(data)

    elif opcion==3:
        cambiar_estado_tarea(data)

    elif opcion==4:
        eliminar_tarea(data)

    elif opcion==5:
        booleanito=False

    else: 
        print("opcion no valida")



with open("data/daticos.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)

print("Cambios guardados correctamente.")