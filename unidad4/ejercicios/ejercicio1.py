precio = "120"

try:
    
    total = int(precio) + 30
    print(f"El precio total es: {total}")
except ValueError:
    
    print("Error: El precio debe ser un numero valido.")