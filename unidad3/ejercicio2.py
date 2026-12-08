#  Guarda el texto "Teclado" en la variable producto.
producto = "Teclado"
#Declaramos la variable precio y le asignamos 83.30
precio = 83.30
#Declaramos la variable total y le asignamos el resultado de multiplicar precio por 3
total = precio * 3
#Declaramos la variable descuento y le asignamos 0.15
descuento = 0.15
#Mostramos el resultado en pantalla usando f-string y .format()
print(f"{producto}: ${total:.2f}")
#Mostramos el resultado en pantalla usando f-string y .format() para el descuento
print("{}: ${:.2f}".format(producto, total))
#Mostramos el resultado en pantalla usando f-string y .format() para el descuento
print("Descuento:", format(descuento, ".0%"))
#se declara la variable unitario y se le asigna el valor de precio formateado a 2 decimales con el simbolo
unitario = f"${precio:.2f}"
#se muestra el valor de unitario en pantalla con un ancho de 9 caracteres, alineado a la derecha
print(f"Unitario: {unitario:>9}")