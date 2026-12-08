def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "No se puede dividir entre 0"

try:
    numero1 = float(input("INGRESA EL PRIMER NUMERO: "))
    numero2 = float(input("INGRESA EL SEGUNDO NUMERO: "))
    
    resultado_suma = sumar(numero1, numero2)
    resultado_resta = restar(numero1, numero2)
    resultado_multiplicacion = multiplicar(numero1, numero2)
    resultado_dividir = dividir(numero1, numero2)

except ValueError:
    print("DEBES DE INGRESAR NUMEROS NO LETRAS. NO=hola, SI=1")
else:
    print(f"\nLOS RESULTADOS DE LAS OPERACIONES UTILIZANDO {numero1} Y {numero2} SON:")
    print(f"SUMA: {resultado_suma}")
    print(f"RESTA: {resultado_resta}")
    print(f"MULTIPLICACION: {resultado_multiplicacion}")
    print(f"DIVISION: {resultado_dividir}")
finally:
    print("\nFIN DEL PROGRAMA BUEN DIA :).")