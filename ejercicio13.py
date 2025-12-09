def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def primos_en_rango(inicio, fin):
    lista = []
    for n in range(inicio, fin + 1):
        if es_primo(n):
            lista.append(n)
    return lista

ini = int(input("Inicio: "))
fin = int(input("Fin: "))

print("Primos en el rango:", primos_en_rango(ini, fin))