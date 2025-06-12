import json
import os
import time

tableros = []


def menu_gestion(): """
    1. Gestion de tableros.
    2. Gestion de Listas.
    3. Gestion de Tarjetas.
"""

def menu_tablero(): print("""
    1) Crear tablero.
    2) Ver tableros.
    3) Actualizar tablero.
    4) Eliminar tablero.
    5) Salir. 
""")

def menu_listas(): """
    1) Crear lista dentro de tablero.
    2) Ver listas dentro de tablero.
    3) Actualizar listas de un tablero.
    4) Eliminar una lista.
"""

def menu_tarjetas(): """
    1) Crear una tarjeta dentro de una lista.
    2) Ver tarjeta dentro de una lista. 
    3) Actualizar una tarjeta 
    4) Eliminar una tarjeta.
"""

def submenu_tarjetas():"""
    1) Actualizar titulo.
    2) Descripcion. 
    3) Estado. 
    4) Salir.
"""



def limpiar_pantalla():
    if os.name == 'nt':
        os.system('clear')


def ingreso_tablero_json():
    try:
        # Primero leemos los tableros existentes
        tableros_existentes = []
        try:
            with open("tableros.json", "r") as file:
                tableros_existentes = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        # Agregamos el nuevo tablero a la lista existente
        tableros_existentes.extend(tableros)
        # Guardamos todos los tableros
        with open("tableros.json", "w") as file:
            json.dump(tableros_existentes, file, indent=4)        
    except Exception as e:
        print(f"\nError al guardar el archivo: {str(e)}")


def leer_tablero_json():
    try:
        with open("tableros.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def listado_tableros():
    temp = leer_tablero_json()
    for i, tablero in enumerate(temp):
        print(f"{i+1}. \nNombre: {tablero['Nombre']} \nFases: {tablero['Fases']} \nCategoria: {tablero['Categoria']} \nPrioridades: {tablero['Prioridades']}")

def escribir_tablero():
    try:
        nombre = input("Ingrese nombre del tablero: ")
        fases =  input("Ingrese la fase del proyecto del tablero: ")
        categoria = input("Ingrese la castegoria: ").strip()
        prioridades = input("Ingrese la prioridad: ").strip()
        # Limpiamos la lista global antes de agregar el nuevo usuario
        global tableros
        tableros.clear()
        tableros.append({"Nombre": nombre, "Fases": fases, "Categoria": categoria, "Prioridades": prioridades })
        ingreso_tablero_json()
        print("\nTablero guardado exitozamente ")
    except ValueError as e:
        print("\nError: Asegúrese de ingresar correctamente la informacion")
        

def modificar_tableros():
    try:
        
        nombre = str(input("Ingrese el nombre del tablero a modificar: "))
        global tableros
        tableros = leer_tablero_json()
        tablero_encontrado = False
        
        for tablero in tableros:
            if tablero['Nombre'] == nombre:
                print(f"\nTablero encontrado:")
                print(f"Nombre actual: {tablero['Nombre']}")
                nombre = input("\nIngrese el nuevo nombre del tablero (Enter para mantener actual): ").strip()
                try:
                    fases_input = input("Ingrese la nueva fase (Enter para mantener actual): ").strip()
                    fases = (fases_input) if fases_input else tablero['Fases']
                except ValueError:
                    print("Error: la fase debe ser texto")
                    return
                categoria = input("Ingrese la nueva categoria (Enter para mantener actual): ").strip()
                # Actualizar solo los campos que se modificaron
                if nombre:
                    tablero['Nombre'] = nombre
                tablero['Fases'] = fases
                if categoria:
                    categoria['Categoria'] = categoria
                
                ingreso_tablero_json()
                print("\nTablero modificado exitosamente")
                tablero_encontrado = True
                break
        
        if not tablero_encontrado:
            print("\nNo se encontró ningún tablero con ese nombre")
            
    except ValueError:
        print("\nError: El nombre debe ser str")

def eliminar_tablero():
    try:
        listado_tableros()
        nombre = (input("Ingrese el nombre del tablero a eliminar: "))
        global fases
        fases = leer_tablero_json()
        tablero_encontrado = False
        
        for fase in fases:
            if fase['Nombre'] == nombre:
                fases.remove(fase)
                ingreso_tablero_json()
                print(f"\nEL tablero llamado {nombre} eliminado exitosamente")
                tablero_encontrado = True
                break
        
        if not tablero_encontrado:
            print("\nNo se encontró ningún tablero con ese nombre")
    except ValueError:
        print("\nError: El nombre debe ser str")

def mostrar_archivo_json():
    try:
        with open("tableros.json", "r") as file:
            contenido = json.load(file)
            print("\nContenido del archivo tableros.json:")
            print(json.dumps(contenido, indent=4, ensure_ascii=False))
    except FileNotFoundError:
        print("\nEl archivo tableros.json no existe aún")
    except json.JSONDecodeError:
        print("\nEl archivo tableros.json está vacío o mal formateado")
        
        



while True:
    limpiar_pantalla()
    menu_tablero()
    try:
        option = int(input("Ingrese una opcion: "))
        limpiar_pantalla()
        if option == 1:
            print("RGuardaremos un nuevo tablero")
            escribir_tablero()
            mostrar_archivo_json()
        elif option == 2:
            print("Ingreso tablero")
            listado_tableros()
        elif option == 3:
            print("Modificaremos un tablero")
            modificar_tableros()
            mostrar_archivo_json()
        elif option == 4:
            print("Eliminaremos un tablero")
            eliminar_tablero() 
            mostrar_archivo_json()
        elif option == 5:
            print("Gracias por usar el sistema")
            break
        else:
            print("Opcion no valida")
        
        input("\nPresione Enter para continuar...")
    except ValueError:
        print("\nError: Debe ingresar un número")
        time.sleep(2)
    continue