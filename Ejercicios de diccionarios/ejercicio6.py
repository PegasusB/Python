persona = {}

while True:
    campo = input("¿Qué dato quieres añadir? (Intro para terminar): ").strip().lower()

    if campo == "":
        break

    valor = input(f"Introduce el valor de '{campo}': ")
    persona[campo] = valor
    print(persona)