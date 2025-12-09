import math

r = float(input("Ingresa el radio: "))

area = math.pi * r * r
perimetro = 2 * math.pi * r

print("Área:", round(area, 2))
print("Perímetro:", round(perimetro, 2))