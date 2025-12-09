p1 = float(input("Precio del producto 1: "))
p2 = float(input("Precio del producto 2: "))
p3 = float(input("Precio del producto 3: "))

subtotal = p1 + p2 + p3
igv = subtotal * 0.18
total = subtotal + igv

print("Subtotal:", subtotal)
print("IGV (18%):", igv)
print("Total a pagar:", total)