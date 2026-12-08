#Ejemplo con x crear un archivo nuevo, si el archivo ya existe, se genera un error
try:
    with open("grupo_nuevo.txt", "x", encoding="utf-8") as archivo:
        archivo.write("Marta\n")
    print("Archivo creado.")
except FileExistsError:
    print("El archivo ya existe.")
