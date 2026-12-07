frase = input("Introduce una frase: ").lower()
letra = input("¿Qué letra quieres contar? ").lower()

contador = 0

for caracter in frase:
    if caracter == letra:
        contador += 1

print(f"La letra '{letra}' aparece {contador} veces.")