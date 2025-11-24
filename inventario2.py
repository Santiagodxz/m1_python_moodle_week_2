#Se llama al archivo donde estan declaradas las funcioness
import inventario2_funciones
#Se crea una lista vacia donde se van a agregar los diccionarios con los productos
inventario = []
#Ciclo while para mantener abierto el menu hasta que se escoja la opcion 'salir'
while True:
    #Menu de opciones
    print("---MENU PRINCIPAL --")
    print("1. Agregar un producto.")
    print("2. Mostrar inventario.")
    print("3. Calcular estadísticas.")
    print("4. Salir.")
    #Se le pide al usuario que escoja una opción
    option = input("Seleccione una opción: ")
    #Si escribe 1 se ejecuta el siguiente bloque
    if option == "1":
        #Bucle para permitir ingresar otro producto 
        while True:
            #Se llama a la función para agregar un producto al inventario
            inventario2_funciones.agregar_prodcuto(inventario)
            #Se pregunta al usuario si desea agregar otro producto
            quest_1 = input("Desea agregar otro producto? (s/n): ").lower()
            #Si ingresa un valor diferente a 's' sale del bucle
            if quest_1 != 's':
                break
            
    #Si escribe 2 se ejecuta el siguiente bloque
    elif option == "2":
        #Se llama a la función para mostrar los productos de la lista 'inventario'
        inventario2_funciones.mostrar_inventario(inventario)

    #Si escribe 3 se ejecuta el siguiente bloque
    elif option == "3":

        #Se llama a la función para calcular el valor y la cantidad total de los productos registrados
        inventario2_funciones.calcular_estadisticas(inventario)

    #Si escribe 4 sale del programa
    elif option == "4":
        break

    else:
        print("ERROR: Ingresa una opción válida.")

