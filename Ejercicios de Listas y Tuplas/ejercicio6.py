asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]

for asignatura in asignaturas[:]:
    nota = float(input("Introduce la nota de " + asignatura + ": "))

    if nota >= 5:
        asignaturas.remove(asignatura)

print("Asignaturas que tienes que repetir:")

for asignatura in asignaturas:
    print(asignatura)