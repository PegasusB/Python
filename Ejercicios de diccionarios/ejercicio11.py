# Todo el directorio es una sola cadena. Cada \n marca un salto de línea.
directorio = (
    "nif;nombre;email;teléfono;descuento\n"
    "01234567L;Luis González;luisgonzalez@mail.com;656343576;12.5\n"
    "71476342J;Macarena Ramírez;macarena@mail.com;692839321;8\n"
    "63823376M;Juan José Martínez;juanjo@mail.com;664888233;5.2\n"
    "98376547F;Carmen Sánchez;carmen@mail.com;667677855;15.7"
)

# splitlines() crea una lista con una entrada por línea del directorio.
lineas = directorio.splitlines()

# La línea 0 es la cabecera. Al separarla por punto y coma obtenemos
# ["nif", "nombre", "email", "teléfono", "descuento"].
campos = lineas[0].split(";")

clientes = {}

# [1:] recorre desde la segunda línea, donde empiezan los clientes.
for linea in lineas[1:]:
    # Separamos los cinco datos del cliente actual.
    valores = linea.split(";")

    # zip() une cada campo con el valor que ocupa la misma posición.
    # dict() convierte esas parejas en una ficha con claves como "nombre" y "email".
    ficha = dict(zip(campos, valores))

    # pop() extrae el NIF de la ficha y lo devuelve para usarlo como clave principal.
    nif = ficha.pop("nif")

    # Los datos vienen como texto. Convertimos solo el descuento a número decimal.
    # El NIF y el teléfono siguen siendo texto y conservan sus ceros iniciales.
    ficha["descuento"] = float(ficha["descuento"])

    # Por ejemplo, clientes["01234567L"] pasa a contener la ficha de Luis.
    clientes[nif] = ficha

# Fuera del bucle, el diccionario ya contiene las cuatro fichas.
print(clientes)