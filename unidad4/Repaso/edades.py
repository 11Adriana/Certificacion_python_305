def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("LA EDAD DEBE ESTAR ENTRE 0 Y 120 ")
    return edad