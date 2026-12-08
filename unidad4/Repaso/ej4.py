def convertir_cm_a_m(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Aviso: Formato inválido (debes ingresar un número).")
    else:
        
        metros = centimetros / 100
        print(f"Resultado: {metros}")
    finally:
        
        print("Fin del intento de conversión.\n")


convertir_cm_a_m("250")
convertir_cm_a_m("dos")