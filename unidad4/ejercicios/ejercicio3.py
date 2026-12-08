texto=input("Cuantos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin del registro")