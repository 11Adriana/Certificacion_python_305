def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

try:
    numero1=float(input("INGRESA EL PRIMER NUMERO"))
    numero2=float(input("INGRESA EL SEGUNDO NUMERO"))
    resultado_suma= sumar(numero1,numero2)
    resultado_resta=restar(numero1,numero2)
    resultado_multiplicacion=multiplicar(numero1,numero2)
    resultado_dividir=dividir(numero1,numero2)
except ValueError:
    print("DEBES DE INGRESAR NUMEROS NO LETRAS NO=UNO  SI=1 ")
except ZeroDivisionError:
    print("INGRESA OTRO NUMERO QUE NO SEA 0 YA QUE NO SE PUEDE DIVIDIR ENTRE 0")
else:
    print(f"LOS RESUKTADOS DE LAS OPRACIONES UTILIZANDO,{numero1} y , {numero2} son:")
    print(f"SUMA:{resultado_suma}")
    print(f"RESTA:{resultado_resta}")
    print(f"MULTIPLICACION:{resultado_multiplicacion}")
    print(f"DIVISION:{resultado_dividir}")
finally:
    print("\nFIN DEL PROGRAMA BUEN DIA :).")



