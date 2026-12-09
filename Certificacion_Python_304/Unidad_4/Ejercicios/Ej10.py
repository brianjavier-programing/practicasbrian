import unittest
"""Convertir grados Celsius a Fahrenheit"""
def caf(c):
    return c * 9 / 5 + 32
class PruebaTemperatura(unittest.TestCase):
    def test_c_g(self):
        self.assertEqual(caf(0),32)
    def test_td(self):
        self.assertAlmostEqual(caf(37.2),98.96)