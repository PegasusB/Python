precios = {
    "plátano": 1.35,
    "manzana": 0.80,
    "pera": 0.85,
    "naranja": 0.70
}

fruta = input("¿Qué fruta quieres comprar? ").strip().lower()

if fruta in precios:
    kilos = float(input("¿Cuántos kilos quieres? ").replace(",", "."))
    total = precios[fruta] * kilos
    print(f"El precio total es {total:.2f} €.")
else:
    print("Esa fruta no está en el diccionario.")