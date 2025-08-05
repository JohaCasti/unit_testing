import unittest
from src.calculadora import suma, resta, multiplicacion, division

class TestCalculadora(unittest.TestCase):

    def test_suma(self):
        assert suma(2, 3) == 5

    def test_resta(self):
        assert resta(5, 3) == 2

    def test_multiplicacion(self):
        assert multiplicacion(2, 3) == 6
        
    def test_division(self):
        result = division(10, 2)
        excepted = 5
        assert result == excepted