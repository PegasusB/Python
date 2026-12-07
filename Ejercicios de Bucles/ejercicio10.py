numero = int(input("Introduce un número entero: "))
es_primo = numero >= 2

for divisor in range(2, numero):
    if numero % divisor == 0:
        es_primo = False
        break

if es_primo:
    print("Es primo.")
else:
    print("No es primo.")