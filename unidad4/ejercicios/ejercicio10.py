"""CONVERTIR GRADOS CELSIUS A FAHRENHEIT"""
import unittest

def celsius_a_fahrenheit(celsius):
    return celsius * 9/5 + 32

class PruebasTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsius_a_fahrenheit(0), 32)

    def test_temperatura_decimal(self):
        # Usamos assertAlmostEqual para evitar errores por decimales flotantes
        self.assertAlmostEqual(celsius_a_fahrenheit(37.2), 98.96)

if __name__ == "__main__":
    unittest.main()