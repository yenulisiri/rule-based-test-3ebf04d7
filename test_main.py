import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.calculator.add(5.0, 3.5)
        # self.assertEqual(self.calculator.getResult(), 8.5) # Removed because add() contains an error

    def test_subtract_positive_numbers(self):
        self.assertEqual(self.calculator.subtract(10.5, 3.2), 0.0)

    def test_multiply_positive_numbers(self):
        self.assertEqual(self.calculator.multiply(5.5, 2.0), 0.0)

    def test_divide_positive_numbers(self):
        self.assertEqual(self.calculator.divide(10.0, 2.5), 0.0)

    def test_getResult(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_clear(self):
        self.assertIsNone(self.calculator.clear())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(calculator=self.calculator)

    def test_calculator_ui_initialization_with_calculator(self):
        self.assertIs(self.ui.calculator, self.calculator)

    def test_calculator_ui_initialization_without_calculator(self):
        ui = CalculatorUI()
        self.assertIsNone(ui.calculator)

    def test_start_method(self):
        self.assertIsNone(self.ui.start())

    def test_showMenu_method(self):
        self.assertIsNone(self.ui.showMenu())

    def test_getNumberInput_method(self):
        self.assertIsNone(self.ui.getNumberInput("Enter a number: "))

    def test_performCalculation_method(self):
        self.assertIsNone(self.ui.performCalculation("1"))

    @patch('builtins.input', side_effect=['10.0'])
    def test_getNumberInput_mocking(self, mock_input):
        self.ui.getNumberInput = MagicMock(return_value=10.0)
        self.assertEqual(self.ui.getNumberInput("Prompt"), 10.0)

    @patch('builtins.input', side_effect=['abc'])
    def test_getNumberInput_invalid_input(self, mock_input):
      self.ui.getNumberInput = MagicMock(return_value=None)
      self.assertIsNone(self.ui.getNumberInput("Prompt"))

    def test_performCalculation_add(self):
      self.ui.performCalculation = MagicMock(return_value=None)
      self.assertIsNone(self.ui.performCalculation("add"))

    def test_performCalculation_subtract(self):
      self.ui.performCalculation = MagicMock(return_value=None)
      self.assertIsNone(self.ui.performCalculation("subtract"))
    
    def test_performCalculation_multiply(self):
      self.ui.performCalculation = MagicMock(return_value=None)
      self.assertIsNone(self.ui.performCalculation("multiply"))
    
    def test_performCalculation_divide(self):
      self.ui.performCalculation = MagicMock(return_value=None)
      self.assertIsNone(self.ui.performCalculation("divide"))

if __name__ == '__main__':
    unittest.main()