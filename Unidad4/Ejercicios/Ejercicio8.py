"""Pruebas unitarias"""
import unittest
def precio(cantidad):
    if cantidad < 0:
        raise ValueError("Cantidad negativa")
    return cantidad * 25

class PruebasPrecio(unittest.TestCase):
    def test_compra(self):
        self.assertEqual(precio(3), 75)
    def test_cantidad_negativa(self):
        with self.assertRaises(ValueError):
            precio(-1)
if __name__ == "__main__":
    sunittest.main()