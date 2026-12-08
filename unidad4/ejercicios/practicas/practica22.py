import unittest


def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


class PruebasCalculadora(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(10, 5), 15)

    def test_resta(self):
        self.assertEqual(resta(10, 5), 5)

    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(10, 5), 50)

    def test_division(self):
        self.assertEqual(division(10, 5), 2)


if __name__ == "__main__":
    unittest.main()