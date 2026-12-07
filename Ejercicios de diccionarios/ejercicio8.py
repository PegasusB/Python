traducciones = {}

entrada = input("Introduce pares separados por comas (ej. hola:hello, amigo:friend): ")

for par in entrada.split(","):
    espanol, ingles = par.split(":", 1)
    traducciones[espanol.strip().lower()] = ingles.strip()

frase = input("Introduce una frase en español: ")
resultado = []

for palabra in frase.split():
    traduccion = traducciones.get(palabra.lower(), palabra)
    resultado.append(traduccion)

print(" ".join(resultado))