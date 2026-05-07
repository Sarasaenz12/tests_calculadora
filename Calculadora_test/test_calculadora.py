import unittest

from calculadora import Calculadora

class TestCalculadora(unittest.TestCase):

    def setUp(self):
        # Se ejecuta antes de cada prueba
        self.calc = Calculadora()

    def test_sumar_dos_positivos(self):
        resultado = self.calc.sumar(3, 5)
        self.assertEqual(resultado, 8)

    def test_restar(self):
        resultado = self.calc.restar(10, 4)
        self.assertEqual(resultado, 6)

    def test_multiplicar(self):
        resultado = self.calc.multiplicar(3, 4)
        self.assertEqual(resultado, 12)

    def test_dividir(self):
        resultado = self.calc.dividir(10, 2)
        self.assertEqual(resultado, 5.0)

if __name__ == '__main__':
    unittest.main()