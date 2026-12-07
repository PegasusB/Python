numero = int(input("Introduce un número entero positivo: "))

impares = []
for impar in range(1, numero + 1, 2):
    impares.append(impar)

print(*impares, sep=", ")