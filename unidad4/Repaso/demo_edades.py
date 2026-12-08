from edades import validar_edad
for edad in (20, -1):
    try:
        print(validar_edad(edad))
    except ValueError as error:
        print(error)
    