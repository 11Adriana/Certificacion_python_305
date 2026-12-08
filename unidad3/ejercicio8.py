"""Examinar un borrador """

import os # Permite eliminar un archivo con os.remove()
try:
    # Buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("asistentes.txt")
except FileNotFoundError:
    # Si python no encuentra el archivo muestra este aviso
    print("El archivo ya no existe")