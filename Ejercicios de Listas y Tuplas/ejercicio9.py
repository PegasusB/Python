palabra = input("Introduce una palabra: ").lower()

for vocal in "aeiou":
    cantidad = palabra.count(vocal)
    print(f"{vocal}: {cantidad}")
