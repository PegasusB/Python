facturas = {}
cobrado = 0.0

while True:
    print("\n1. Añadir factura")
    print("2. Pagar factura")
    print("3. Terminar")
    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        numero = input("Número de factura: ").strip()

        if numero in facturas:
            print("Ya existe una factura pendiente con ese número.")
        else:
            coste = float(input("Coste de la factura: ").replace(",", "."))
            facturas[numero] = coste

    elif opcion == "2":
        numero = input("Número de la factura que quieres pagar: ").strip()

        if numero in facturas:
            importe = facturas.pop(numero)
            cobrado += importe
            print(f"Factura {numero} pagada.")
        else:
            print("No hay ninguna factura pendiente con ese número.")

    elif opcion == "3":
        break

    else:
        print("Elige 1, 2 o 3.")
        continue

    pendiente = sum(facturas.values())
    print(f"Cantidad cobrada: {cobrado:.2f} €")
    print(f"Cantidad pendiente de cobro: {pendiente:.2f} €")