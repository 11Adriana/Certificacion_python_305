with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    # Lee solo la primera línea.
    primera = archivo.readline()
    print("Primera línea:", repr(primera))
    # Lee todo lo que queda y lo devuelve en una sola cadena.
    resto = archivo.read()
    print("Texto restante:", repr(resto))
    # El cursor ya está al final del archivo.
    print("Lectura al final:", repr(archivo.readline()))
    # Regresa el cursor al inicio para leer otra vez.
    archivo.seek(0)
    # Recorre las líneas una por una.
    for linea in archivo:
        print(linea.rstrip("\n"))