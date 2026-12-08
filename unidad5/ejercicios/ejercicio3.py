import os

carpeta = os.path.join("Catalogo", "reportes")
os.makedirs(carpeta, exist_ok=True)
ruta = os.path.join(carpeta, "mayo.csv")

# 1. Se agregó "as archivo"
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("Productos,total\n")


base = os.path.basename(ruta)
nombre_base, extension = os.path.splitext(base)

print("Ruta absoluta", os.path.abspath(ruta))
print("Nombre base:", base, "| Extension:", extension)
print("Existe archivo:", os.path.exists(ruta))  
print("Carpeta:", os.path.dirname(ruta))
print("Contenido carpeta:", sorted(os.listdir(carpeta)))