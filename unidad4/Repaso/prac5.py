def convertir(texto):
    try:
        return int(texto)
    finally:
        print("FIN DE LA CONVERSACION")
print(convertir("8"))
try:
    print(convertir("ocho"))
except ValueError as error:
    print("EL CODIGO QUE LLAMO DETECTO UN ERROR")