"""PROGRAMA QUE CALCULA EN DOBLE DE UN  NUMERO """
texto= input("Numero entero:")
try:
    numero= int(texto)
except ValueError:
    print("El deto no es un entero")
else:
    print(f"El doble es {numero*2}")