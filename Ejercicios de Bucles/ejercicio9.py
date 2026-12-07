contrasena_correcta = "contraseña"
intento = input("Introduce la contraseña: ")

while intento != contrasena_correcta:
    intento = input("Contraseña incorrecta. Inténtalo otra vez: ")

print("Contraseña correcta.")