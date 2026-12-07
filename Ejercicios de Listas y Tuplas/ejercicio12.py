A = [[1, 2, 3],
     [4, 5, 6]]

B = [[-1, 0],
     [ 0, 1],
     [ 1, 1]]

resultado = []

for fila in A:
    nueva_fila = []

    for columna in range(len(B[0])):
        suma = 0

        for k in range(len(fila)):
            suma += fila[k] * B[k][columna]

        nueva_fila.append(suma)

    resultado.append(nueva_fila)

for fila in resultado:
    print(fila)