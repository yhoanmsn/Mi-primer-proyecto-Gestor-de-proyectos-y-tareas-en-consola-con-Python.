# Lista donde se almcenarán las tareas o proyectos.
tareas = []

# Función para mostrar un menú de opciones.
def mostrar_menu():
    print("**************************************************")
    print(" GESTOR DE TAREAS Y PROYECTOS ")
    print("1) Agregar nueva tarea")
    print("2) Listar todas las tareas")
    print("3) Marcar tarea como completada")
    print("4) Eliminar tarea")
    print("5) Salir")

    return input("Seleccione una opcion: ")

# Función para agregar una tarea o proyecto a la lista 'tarea'.
def agregar_tarea(lista_tareas):
    print("- - - AGREGAR TAREA - - -")
    titulo = input("Ingrese el titulo del proyecto: ")
    prioridad = input("Ingrese el nivel de prioridad (Alta / Media / Baja): ")
    nuevo_id = len(lista_tareas) + 1

    # Creamos diccionario donde almacenamos información de la tarea o proyecto en distintas variables.
    nueva_tarea = {
        "id" : nuevo_id,
        "titulo": titulo,
        "prioridad": prioridad,
        "completada": False
    }

    # Función 'append' para agregar la nueva tarea o proyecta a la lista
    lista_tareas.append(nueva_tarea)
    print(f"Se ha agregado {titulo} con exito! (ID: {nuevo_id})")

# Función para mostrar una lista de tareas o proyectos.
def listar_tareas(lista_tareas):

    # Validación por si aún no hay ninguna tarea agregada a la lista.
    if not lista_tareas:
        print("No hay ningún proyecto registrado!")
        return

    # Muestra en pantalla una lista de proyectos o tareas el ID de la tarea, el titulo, si estan completadas o no y nivel de prioridad.
    print(" - - - LISTA DE TAREAS - - -")
    for tarea in lista_tareas:
        estado = "[X]" if tarea['completada'] else "[]"
        print(f"{estado} ID: {tarea['id']} / {tarea['titulo']} (prioridad: {tarea['prioridad']})")


# Funcion para marcar una tarea o proyecto como completado.
def completar_tarea(lista_tareas):

    # Validación por si no hay ninguna tarea agregada a la lista.
    if not lista_tareas:
        print("NO hay tareas para marcar como completadas.")
        return

    # Llamamos a la función 'listar_tareas' para que nos permita usar los datos de la lista.
    listar_tareas(lista_tareas)

    try:
        id_completar = int(input("Ingrese el ID de la tarea a marcar como comletada: "))
        encontrada = False
        for tarea in lista_tareas:
            # Usamos el 'id' del diccionario para verificar si la tarea que esta siendo requerida, existe.
            if tarea['id'] == id_completar:
                tarea['completada'] = True
                print(f"{tarea['titulo']} marcada como comletada")
                encontrada = True
                break
        if not encontrada:
            print("No se encontró ninguna tarea con ese ID")
    except ValueError:
        print("Error: debe ingresar un número entero válido")

# Función para eliminar tareas o proyectos
def eliminar_tarea(lista_tareas):

    # Una validación para verificar si hay tareas o proyectos en la lista
    if not lista_tareas:
        print("No hay tareas para eliminar.")
        return

    # Llamamos a la funcion 'listar_tareas' para que nos permitas usar los datos de la lista
    listar_tareas(lista_tareas)
    try:
        id_eliminar = int(input("Ingrese el ID de la tarea que quiere eliminar: "))

        encontrada = False
        for tarea in lista_tareas:

            # Usamos el 'id' del diccionario para verificar si la tarea que esta siendo requerida, existe.
            if tarea['id'] == id_eliminar:
                # Función para eliminar el elemento de la lista de tarea.
                lista_tareas.remove(tarea)
                print(f"Tarea {tarea['titulo']} ha sido eliminada con exito")
                encontrada = True
                break

        if not encontrada:
            print("No se encontró ninguna tarea con ese ID")
    except ValueError:
        print("Error: Debe ingresar un numero entero valido")

# Creamos una variales con un valor booleano 'True' para entrar en el ciclo while.
continuar = True

# Inicio del bucle while.
while continuar:

    # Creamos una variable para acceder a la función 'mostrar_menú'.
    opcion = mostrar_menu()

    # Usamos un 'if' y 'elif' para poder acceder a las diferentes opciones según escoja el usuario.

    if opcion == "1":
        agregar_tarea(tareas)   
    elif opcion == "2":
        listar_tareas(tareas)
    elif opcion == "3":
        completar_tarea(tareas)
    elif opcion == "4":
        eliminar_tarea(tareas)
    elif opcion == "5":
        print("Hasta luego!")
        continuar = False
    else:
        print("No válido") 

# FIN


    