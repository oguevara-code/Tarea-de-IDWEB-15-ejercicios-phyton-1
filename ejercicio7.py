while True:
    try:
        n = int(input("Ingresa un número entero: "))
        break
    except:
        print("Error. Debes ingresar un número entero.")

suma = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        suma += i

print("La suma de los pares es:", suma)