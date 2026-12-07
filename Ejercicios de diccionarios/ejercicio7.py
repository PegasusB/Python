cesta = {}

while True:
    articulo = input("Introduce un artículo (Intro para terminar): ").strip().lower()

    if articulo == "":
        break

    precio = float(input("Introduce su precio en euros: ").replace(",", "."))
    cesta[articulo] = precio

print("\nLista de la compra")
total = 0

for articulo, precio in cesta.items():
    print(f"{articulo:<20} {precio:>7.2f} €")
    total += precio

print(f"{'Total':<20} {total:>7.2f} €")