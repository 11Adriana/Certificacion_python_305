texto= input("Divisorde 12:")
try:
    print(12 / int(texto))
except ValueError:
    print("Escribe un numero entero")
except ZeroDivisionError:
    print("El divisor debe ser diferente a cero")


