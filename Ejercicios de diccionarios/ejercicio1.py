divisas = {"Euro": "€", "Dollar": "$", "Yen": "¥"}

divisa = input("Introduce una divisa (Euro, Dollar o Yen): ").strip().capitalize()

if divisa in divisas:
    print(divisas[divisa])
else:
    print("Esa divisa no está en el diccionario.")