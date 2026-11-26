numGanador = []

for i in range(6):
    numeros = int(input("Introduce los numeros ganadores: "))
    numGanador.append(numeros)
    numGanador.sort()
print("Estos son los numeros ganadores ordenados",numGanador)