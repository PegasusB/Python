persona = {}

persona["nombre"] = input("Introduce tu nombre: ")
persona["edad"] = int(input("Introduce tu edad: "))
persona["direccion"] = input("Introduce tu dirección: ")
persona["telefono"] = input("Introduce tu teléfono: ")

print(f"{persona['nombre']} tiene {persona['edad']} años, "
      f"vive en {persona['direccion']} y su número de teléfono es {persona['telefono']}.")