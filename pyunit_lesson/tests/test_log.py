import pytest
from app.main import Calculator, InvalidInputException

@pytest.fixture
def calc():
    return Calculator()

class TestCalculatorLog:

    @pytest.mark.parametrize("a, base, expected", [
        (2.718281828459045, 2.718281828459045, 1),
        (100, 10, 2),
        (8, 2, 3),
    ])
    def test_log_valid_inputs(self, calc, a, base, expected):
        """Тест на правильные значения"""
        assert pytest.approx(calc.log(a, base)) == expected

    @pytest.mark.parametrize("a, base", [
        ("строка", 10),
        (10, "строка"),
        ("a2", 2),
        (None, 10)
    ])
    def test_log_invalid_type(self, calc, a, base):
        """Тест на неправильные типы данных"""
        with pytest.raises(TypeError):
            calc.log(a, base)

    @pytest.mark.parametrize("a, base, expected_exception", [
        (0, 10, InvalidInputException),
        (-5, 2, InvalidInputException),
        (10, 0, InvalidInputException),
        (10, -2, InvalidInputException),
        (10, 1, ZeroDivisionError), 
    ])
    def test_log_invalid_input_exception(self, calc, a, base, expected_exception):
        """Тест на выход за область допустимых значений"""
        with pytest.raises(expected_exception):
            calc.log(a, base)

