palabra = input("Introduce una palabra: ")

for posicion in range(len(palabra) - 1, -1, -1):
    print(palabra[posicion])