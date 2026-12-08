for texto in ("12","doce"):
    print(f"ENTRADA: {texto}")
    try:
        numero = int(texto)
        print(f"CONVERTIDO: {numero}")
    except ValueError:
        print("NO SE PUDO CONVERTIR")
    print("FIN DEL INTENTO")