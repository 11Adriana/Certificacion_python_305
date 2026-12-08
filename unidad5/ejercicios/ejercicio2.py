"""ORGANIZADOR DE ARCHIVOS"""
import os
carpeta = "laboratorios.os"
print("Directorio de trabajo", os.getcwd())  
os.makedirs(carpeta, exist_ok=True)

origen = os.path.join(carpeta, "borrador.txt")
destino = os.path.join(carpeta, "reporte.txt")

with open(origen, "w", encoding="utf-8") as archivo:  
    archivo.write("INVENTARIO DE DE PRACTICA ")

os.replace(origen, destino)  
print(sorted(os.listdir(carpeta)))