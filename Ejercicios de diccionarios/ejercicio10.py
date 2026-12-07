# Cada NIF será una clave y su valor será un diccionario con los datos del cliente.
clientes = {}

# El menú se repite hasta que el usuario elige la opción 6.
while True:
    print("\n1. Añadir cliente")
    print("2. Eliminar cliente")
    print("3. Mostrar cliente")
    print("4. Listar todos los clientes")
    print("5. Listar clientes preferentes")
    print("6. Terminar")

    # input() devuelve texto, por eso comparamos con "1", "2", etc.
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        # Usamos mayúsculas para que "01234567l" y "01234567L" sean la misma clave.
        nif = input("NIF: ").strip().upper()

        if nif in clientes:
            print("Ya existe un cliente con ese NIF.")
            # Volvemos al menú antes de sobrescribir la ficha existente.
            continue

        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")

        # Repetimos la pregunta hasta recibir una "s" o una "n".
        respuesta = input("¿Es preferente? (s/n): ").strip().lower()
        while respuesta not in ("s", "n"):
            respuesta = input("Introduce s o n: ").strip().lower()

        # Guardamos toda la ficha en el diccionario bajo el NIF introducido.
        clientes[nif] = {
            "nombre": nombre,
            "dirección": direccion,
            "teléfono": telefono,
            "correo": correo,
            "preferente": respuesta == "s"  # Guarda True para "s" y False para "n".
        }
        print("Cliente añadido.")

    elif opcion == "2":
        nif = input("NIF del cliente que quieres eliminar: ").strip().upper()

        # Comprobamos que el NIF existe antes de borrar su ficha completa.
        if nif in clientes:
            del clientes[nif]
            print("Cliente eliminado.")
        else:
            print("No hay ningún cliente con ese NIF.")

    elif opcion == "3":
        nif = input("NIF del cliente que quieres consultar: ").strip().upper()

        if nif in clientes:
            print(f"NIF: {nif}")
            # Recorremos la ficha de una sola persona.
            # En la primera vuelta, campo es "nombre" y valor es su nombre.
            for campo, valor in clientes[nif].items():
                print(f"{campo.capitalize()}: {valor}")
        else:
            print("No hay ningún cliente con ese NIF.")

    elif opcion == "4":
        print("\nTodos los clientes")
        # Ahora recorremos el diccionario principal.
        # En cada vuelta obtenemos un NIF y la ficha que le corresponde.
        for nif, cliente in clientes.items():
            print(f"{nif} - {cliente['nombre']}")

    elif opcion == "5":
        print("\nClientes preferentes")
        for nif, cliente in clientes.items():
            # Solo imprimimos la fila si "preferente" vale True.
            if cliente["preferente"]:
                print(f"{nif} - {cliente['nombre']}")

    elif opcion == "6":
        # break sale del bucle del menú y el programa termina.
        break

    else:
        print("Elige una opción del 1 al 6.")