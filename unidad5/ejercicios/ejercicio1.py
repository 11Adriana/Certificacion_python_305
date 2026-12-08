import io
with io.StringIO() as registro:
    registro.write ("Marcelo\n")
    registro.write ("Obed\n")
    registro.seek(0)
    contenido = registro.read()
with io.open("registro.txt", "w", encoding="utf-8") as archivo:
    archivo.write(contenido)
print(contenido, end="")