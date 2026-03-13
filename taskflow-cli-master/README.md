
# TaskFlow CLI

## Descripción del proyecto

TaskFlow CLI es una aplicación de consola desarrollada en Python que permite gestionar tareas de manera simple desde la terminal. El sistema permite crear, listar, completar y eliminar tareas, manteniendo la información almacenada en un archivo JSON.



## Planteamiento del problema

Muchas personas necesitan una forma simple de organizar sus tareas diarias sin depender de aplicaciones complejas. Se propone desarrollar una herramienta ligera que permita gestionar tareas desde la línea de comandos.



## Objetivo del sistema

Desarrollar una aplicación de consola que permita a los usuarios gestionar sus tareas personales mediante operaciones básicas como creación, listado, actualización y eliminación de tareas.



## Solución propuesta

Se implementó una aplicación CLI en Python que permite almacenar las tareas en un archivo JSON, garantizando persistencia de los datos entre ejecuciones del programa.



## Funcionalidades implementadas

- Crear tareas
- Listar tareas
- Marcar tareas como completadas
- Eliminar tareas
- Guardar tareas en archivo JSON
- Cargar tareas al iniciar el programa

## Tecnologías utilizadas

- Python
- JSON
- Git
- GitHub

# Manejo de errores
El sistema presenta errores a la hora de llamar el json
![alt text](image.png)
Se soluciono agregando la direccion de la carpeta donde estaba el json
![alt text](image-1.png)
Le comente al equipo de trabajo para que lo solucionaran en sus ramas
![alt text](image-2.png)
## Instalación y ejecución

1. Clonar el repositorio:

git clone <URL_DEL_REPOSITORIO>

2. Entrar a la carpeta del proyecto:

cd Los_Super_Especiales_Scrum

3. Ejecutar el programa:

python src/main.py
## Comandos disponibles

1. Crear tarea
2. Listar tareas
3. Cambiar estado de tarea
4. Eliminar tarea
5. Salir del programa
## Estructura del proyecto

Los_Super_Especiales_Scrum/

data/
daticos.json

src/
main.py
crear_tareas.py
listar_tareas.py
Marcar_tareas_completadas.py
eliminar_tarea.py

docs/
documentación del proceso SCRUM
## Integrantes del equipo

| Integrante | Rol |
|------------|-----|
| Jhonatan | Product Owner |
| Alejandro | Scrum Master |
| Anderson | Developer |
| Jessica | Developer |
| Sebastián | Developer |
## Aplicación de la metodología SCRUM

Durante el desarrollo del proyecto se aplicó la metodología Scrum para organizar el trabajo del equipo.

Se realizaron las siguientes ceremonias:

- Sprint Planning
- Daily Stand-up
- Sprint Review
- Sprint Retrospective
- Backlog Refinement

Además se gestionaron las tareas mediante un tablero Kanban y se definieron historias de usuario y criterios de aceptación.
## Reflexión final

La aplicación de Scrum permitió organizar el trabajo del equipo de manera estructurada y facilitar la colaboración entre los integrantes.  
El uso de control de versiones con GitHub ayudó a integrar el código desarrollado por cada miembro del equipo y mejorar la comunicación durante el desarrollo del proyecto.