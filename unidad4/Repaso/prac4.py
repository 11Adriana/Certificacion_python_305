def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("TEMPERTURA INVALIDA")
    else:
        print(f"TEMAPERATURA:{grados:.1f} C")
mostrar_temperatura("22.5")
mostrar_temperatura("Frio")
