# ============================================================
# app.py
# Archivo principal del programa.
# Controla el menú y llama a las funciones que manejan el inventario.
# ============================================================

# Importamos todas las funciones de servicios.py
# y las funciones de archivos.py que guardan y cargan CSV
from servicios import *
from archivos import guardar_csv, cargar_csv

# Mensaje de bienvenida
print("=== BIENVENIDO AL SISTEMA DE INVENTARIO ===")

# Bucle principal que mantiene el programa activo hasta que el usuario decida salir
while True:
    
    # Mostramos el menú y pedimos al usuario que elija una opción
    opcion = mainMenu()

    # =======================================
    # Opción 1: Agregar un producto nuevo
    # =======================================
    if opcion == 1:
        add_product()  # Llama a la función que pide nombre, precio y cantidad y agrega a la lista

    # =======================================
    # Opción 2: Mostrar todos los productos
    # =======================================
    elif opcion == 2:
        show_inventory()  # Llama a la función que imprime todos los productos

    # =======================================
    # Opción 3: Buscar un producto por nombre
    # =======================================
    elif opcion == 3:
        search_product()  # Busca un producto en la lista y muestra sus datos

    # =======================================
    # Opción 4: Actualizar precio o cantidad
    # =======================================
    elif opcion == 4:
        update_product()  # Permite modificar un producto existente

    # =======================================
    # Opción 5: Eliminar un producto
    # =======================================
    elif opcion == 5:
        delete_product()  # Borra un producto de la lista si existe

    # =======================================
    # Opción 6: Ver estadísticas del inventario
    # =======================================
    elif opcion == 6:
        inventory_stats()  # Muestra total de productos, valor total, más caro y más cantidad

    # =======================================
    # Opción 7: Guardar inventario en CSV
    # =======================================
    elif opcion == 7:
        ruta = input("Ingrese la ruta para guardar el CSV: ")  # Pregunta dónde guardar el archivo
        guardar_csv(ruta)  # Guarda los productos en un archivo CSV

    # =======================================
    # Opción 8: Cargar inventario desde CSV
    # =======================================
    elif opcion == 8:
        ruta = input("Ingrese la ruta del CSV a cargar: ")  # Pregunta el archivo a cargar
        productos, errores = cargar_csv(ruta)  # Lee el CSV y valida los datos
        
        if productos:  # Si se cargaron productos válidos
            print(f"{len(productos)} productos cargados, {errores} filas inválidas.")
            op = input("¿Sobrescribir inventario actual? (S/N): ").upper()  # Pregunta si sobrescribir

            if op == "S":
                # Sobrescribe la lista actual
                added_products.clear()  # Borra inventario actual
                added_products.extend(productos)  # Agrega los nuevos productos
                print("Inventario sobrescrito correctamente.")
            else:
                # Fusiona los productos del CSV con los actuales
                for nuevo in productos:
                    existe = False
                    for actual in added_products:
                        if actual['name'].lower() == nuevo['name'].lower():
                            # Si ya existe, suma la cantidad y actualiza el precio
                            actual['quantity'] += nuevo['quantity']
                            actual['price'] = nuevo['price']
                            existe = True
                            break
                    if not existe:
                        # Si no existe, lo agrega como nuevo producto
                        added_products.append(nuevo)
                print("Inventarios fusionados correctamente.")

    # =======================================
    # Opción 9: Salir del programa
    # =======================================
    elif opcion == 9:
        print("Saliendo del sistema. ¡Hasta luego!")
        break  # Sale del bucle y termina el programa

    # =======================================
    # Opción inválida
    # =======================================
    else:
        print("ERROR: Opción inválida.")  # Si el usuario pone un número fuera del menú