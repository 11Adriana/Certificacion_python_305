
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b


try:
    num1 = float(input("Ingresa el primer número: "))
    num2 = float(input("Ingresa el segundo número: "))
    
    
    res_suma = sumar(num1, num2)
    res_resta = restar(num1, num2)
    res_multi = multiplicar(num1, num2)
    res_div = dividir(num1, num2)

except ValueError:
    print("NO debbes de ingresar numeros escritos con letra solo numero normal ej:2.")
except ZeroDivisionError:
    print(" No se puede realizar la división porque el segundo número es cero.")
else:
    
    print(f"\nResultados con {num1} y {num2}")
    print(f"Suma: {res_suma}")
    print(f"Resta: {res_resta}")
    print(f"Multiplicación: {res_multi}")
    print(f"División: {res_div}")
finally:
    
    print("\nFin de la ejecución del programa.")