altura = int(input("Introduce la altura del triángulo: "))

for fila in range(1, altura + 1):
    primer_impar = 2 * fila - 1
    print(*range(primer_impar, 0, -2))