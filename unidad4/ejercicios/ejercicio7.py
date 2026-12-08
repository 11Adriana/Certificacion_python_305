def costo_boletos(cantidad):
    if cantidad <= 0:
        raise ValueError("LA CANTIDAD DEBE SER POSITIVA")
    return cantidad * 60

try:
    print(costo_boletos(0))
except ValueError as error:
    print(error)
total=costo_boletos