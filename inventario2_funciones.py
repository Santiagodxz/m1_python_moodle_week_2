#Función para agregar un nuevo producto a la lista 'inventario'
def agregar_prodcuto(inventario):
    #Se solicita el nombre del producto
        name = input("Ingrese el nombre del producto: ")
        #Se solicita el precio del producto
        price = float(input("Ingrese el precio: "))
        #Si se ingresa un numero negativo muestra un ERROR y vuelve a solicitar el precio
        while price < 0:
                print("ERROR: Precio no válido")
                price = float(input("Ingrese el precio: "))
        #Si se ingresa un numero negativo muestra un ERROR y vuelve a solicitar la cantidad
        quant = int(input("Ingrese la cantidad: "))
        while quant < 0:
            print("ERROR: Cantidad no válida")
            quant = int(input("Ingrese la cantidad: "))
        #Se crea un diccionario con los valores ingresados por el usuario
        producto = {
            'nombre': name,
            'precio': price,
            'cantidad': quant
        }
        #Se agrega el diccionario con el producto a la lista 'inventario'
        inventario.append(producto)
#Función para mostrar los productos almacenados en la lista 'inventario'
def mostrar_inventario(inventario):
        #Si el inventario está vacío muestra un mensaje que lo indica
        if inventario == []:
            print("El inventario está vacío.")
        else:
            #Bucle para iterar por cada diccionario dentro de la lista 'inventario'
            for item in inventario:
                #Imprime el nombre, precio y cantidad almacenados en cada diccionario
                print(f"Prodcuto: {item['nombre']}  | Precio: {item['precio']}  | Cantidad: {item['cantidad']}")
#Función para calcular la cantidad total y el precio total de los productos en la lista 'inventario'
def calcular_estadisticas(inventario):
    #Bucle para iterar por cada diccionario dentro de la lista 'inventario'
    for item in inventario:
            #Inicializa el valor total de un producto
            valor_producto = 0
            #Inicializa la sumatoria de precio * costo de cada producto en la lista
            valor_total = 0
            #Inicializa la cantidad total de productos en el inventario
            cantidad_total = 0
            #Calcula el valor total de cada producto
            valor_producto += item['precio'] * item['cantidad']
            #Ingresa el valor total de cada producto y lo suma con el valor actual del valor total de los productos
            valor_total += valor_producto
            #Por cada iteracion en la lista suma 1 para calcular la cantidad total de productos
            cantidad_total += 1
    #Imprime el valor total de los productos
    print(f"El valor total del inventario es: {valor_total}")
    #Imprime la cantidad total de los productos
    print(f"Cantidad total de productos: {cantidad_total}")