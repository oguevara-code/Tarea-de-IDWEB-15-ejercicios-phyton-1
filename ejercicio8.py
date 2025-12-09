def es_primo(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

for _ in range(5):
    n = int(input("Ingresa un número para verificar si es primo: "))
    print(es_primo(n))