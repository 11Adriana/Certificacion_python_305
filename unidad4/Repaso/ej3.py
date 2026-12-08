def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"ESCRIBE UN ENTERO ({error})")
        return None
    except ZeroDivisionError as error:
        print("DEBE HABER AL MENOS DE UNA PERSONA")
        return None


print("Resultado de repartir(20, '5'):", repartir(20, "5"))
print("-" * 40)

print("Resultado de repartir(20, '0'):")
repartir(20, "0")
print("-" * 40)

print("Resultado de repartir(20, '5.5'):")
repartir(20, "5.5")