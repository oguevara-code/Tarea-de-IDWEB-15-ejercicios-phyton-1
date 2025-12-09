def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

x = int(input("Ingresa el primer número: "))
y = int(input("Ingresa el segundo número: "))

print("El MCD es:", mcd(x, y))