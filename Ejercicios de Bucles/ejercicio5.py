capital = float(input("¿Cuántos euros vas a invertir? "))
interes = float(input("Introduce el interés anual en porcentaje: "))
anios = int(input("¿Durante cuántos años? "))

for anio in range(1, anios + 1):
    capital = capital + capital * interes / 100
    print(f"Año {anio}: {capital:.2f} €")