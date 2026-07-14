class Calculadora:
    def sumar(self, a, b):
        return a + b
    def restar(self, a, b):
        return a - b
    def produto(self, a, b):
        return a * b
    def division(self, a, b):
        if b == 0:
            return "No se puede dividir entre cero"
        return a / b
    
        