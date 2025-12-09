inventario = {}

def agregar_producto():
    nombre = input("Nombre del producto: ")
    cantidad = int(input("Cantidad: "))

    if nombre in inventario:
        inventario[nombre] += cantidad
    else:
        inventario[nombre] = cantidad

def mostrar_inventario():
    print("\nInventario completo:")
    for nombre, cantidad in inventario.items():
        print(nombre, ":", cantidad)

def buscar_producto():
    nombre = input("Producto a buscar: ")
    if nombre in inventario:
        print("Cantidad disponible:", inventario[nombre])
    else:
        print("No existe en el inventario.")

while True:
    print("\n1. Agregar/actualizar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Salir")

    op = input("Opción: ")

    if op == "1":
        agregar_producto()
    elif op == "2":
        mostrar_inventario()
    elif op == "3":
        buscar_producto()
    elif op == "4":
        break
    else:
        print("Opción no válida")