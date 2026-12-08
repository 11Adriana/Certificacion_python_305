archivo = open("registro.txt", "w", encoding="utf-8")

try:
    archivo.write("Inicio de sesion\n")
finally:
    archivo.close()

print(archivo.closed)