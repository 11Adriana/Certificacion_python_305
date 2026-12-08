entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        
        cantidad = int(texto)
        
        
        if 1 <= cantidad <= 100:
            print("Aceptada")
            total_piezas += cantidad
            entradas_aceptadas += 1
        else:
            print("Rechazada por cantidad fuera de rango")
            
    except ValueError:
        
        print("Rechazada por formato")
        
    print("Fin del intento")


print(f"\nTotal de piezas: {total_piezas}")
print(f"Número de entradas aceptadas: {entradas_aceptadas}")