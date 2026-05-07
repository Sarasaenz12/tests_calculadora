class Calculadora:

    def _validar_numeros(self, a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Los operandos deben ser números")

    def sumar(self, a, b):
        self._validar_numeros(a, b)
        return a + b

    def restar(self, a, b):
        self._validar_numeros(a, b)
        return a - b

    def multiplicar(self, a, b):
        self._validar_numeros(a, b)
        return a * b

    def dividir(self, a, b):
        self._validar_numeros(a, b)
        return a / b