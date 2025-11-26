from math_engine.calculator.calculator import Calculator
import pytest

def test_add():
    calc = Calculator()
    result = calc.add(5,4)
    assert result == 9
    assert calc.last_answer == 9
    assert calc.history[-1] == "ADD 5 and 4 = 9"

def test_sub():
    calc = Calculator()
    result = calc.sub(3, 2)
    assert result == 1
    assert calc.last_answer == 1
    assert calc.history[-1] == "SUB 3 and 2 = 1"

def test_mul():
    calc = Calculator()
    result = calc.mul(3, 2)
    assert result == 6
    assert calc.last_answer == 6
    assert calc.history[-1] == "MUL 3 and 2 = 6"


def test_div():
    calc = Calculator()
    result = calc.div(4, 2)
    assert result == 2
    assert calc.last_answer == 2
    assert calc.history[-1] == "DIV 4 and 2 = 2.0"

def test_divisionByZero():
    calc = Calculator()
    with pytest.raises(ZeroDivisionError):
        assert calc.div(4,0)

def test_precision():
    calc = Calculator(precision=3)
    result = calc.div(10, 3)
    assert result == round(10/3, 3)


def test_history():
    calc = Calculator()
    calc.add(1,1)
    calc.sub(10,2)
    calc.mul(33,3)
    assert len(calc.history) == 3