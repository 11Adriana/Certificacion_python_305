def repartir(total,texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"ESCRIBE UN ENTERO ({error})")
    except ZeroDivisionError as error:
        print("DEBE HABER AL MENOS DE UNA PERSONA")
        return None
for entrada in ("4","cero","0"):
    print(repartir(12,entrada))