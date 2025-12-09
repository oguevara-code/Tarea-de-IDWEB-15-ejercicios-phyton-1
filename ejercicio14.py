def agregar_estudiante(dic):
    nombre = input("Nombre del estudiante: ")
    nota = float(input("Nota (0-20): "))
    dic[nombre] = nota

def mostrar_estudiantes(dic):
    print("\nLista de estudiantes:")
    for nombre, nota in dic.items():
        print(nombre, ":", nota)

def mejor_estudiante(dic):
    return max(dic, key=dic.get)

def promedio(dic):
    return sum(dic.values()) / len(dic)

estudiantes = {}

cantidad = int(input("Cuántos estudiantes deseas agregar? "))

for _ in range(cantidad):
    agregar_estudiante(estudiantes)

mostrar_estudiantes(estudiantes)

print("Mejor estudiante:", mejor_estudiante(estudiantes))
print("Promedio general:", promedio(estudiantes))