numero = int(input("Introduce un número entero positivo: "))

cuenta_atras = range(numero, -1, -1)
print(*cuenta_atras, sep=", ")