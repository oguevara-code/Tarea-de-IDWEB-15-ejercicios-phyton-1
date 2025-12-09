def contar_vocales(texto):
    texto = texto.lower()
    vocales = "aeiou"
    total = 0
    cantidad = {"a":0, "e":0, "i":0, "o":0, "u":0}

    for letra in texto:
        if letra in vocales:
            total += 1
            cantidad[letra] += 1

    return total, cantidad

texto = input("Ingresa un texto: ")
total, cant = contar_vocales(texto)

print("Total de vocales:", total)
print("Cantidad por vocal:", cant)