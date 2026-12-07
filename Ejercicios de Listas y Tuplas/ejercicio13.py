entrada = input("Introduce números separados por comas: ")
numeros = []

for texto in entrada.split(","):
    numeros.append(float(texto))

media = sum(numeros) / len(numeros)

suma_cuadrados = 0
for numero in numeros:
    suma_cuadrados += (numero - media) ** 2

desviacion = (suma_cuadrados / len(numeros)) ** 0.5

print("Media:", round(media, 2))
print("Desviación típica:", round(desviacion, 2))