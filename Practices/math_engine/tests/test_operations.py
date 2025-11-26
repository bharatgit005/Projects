from math_engine.operations import add, sub, multiply, divide
import pytest

def test_add():
    assert add(3,4) == 7

def test_sub():
    assert sub(10,1) == 9

def test_mul():
    assert multiply(3, 4) == 12

def test_divide():
    assert divide(4, 5)

def test_DivideByZer0():
    with pytest.raises(ZeroDivisionError):
        divide(4, 0)

#tests for inputs -add
def test_add_invalid_type():
    with pytest.raises(TypeError):
        add("A",3)

def test_add_invalid_type():
    with pytest.raises(TypeError):
        add(3,"r")
def test_add_invalid_types():
    with pytest.raises(TypeError):
        add("r","g")

#tests for inputs -sub
def test_sub_invalid_type():
    with pytest.raises(TypeError):
        sub("A",3)

def test_sub_invalid_type():
    with pytest.raises(TypeError):
        sub(3,"r")
def test_sub_invalid_types():
    with pytest.raises(TypeError):
        sub("r","g")

#tests for inputs -mutliply
def test_multiply_invalid_type():
    with pytest.raises(TypeError):
        multiply("A",3)

def test_multiply_invalid_type():
    with pytest.raises(TypeError):
        multiply(3,"r")

def test_multiply_invalid_types():
    with pytest.raises(TypeError):
        multiply("r","g")

#tests for inputs -divide
def test_divide_invalid_type():
    with pytest.raises(TypeError):
        divide("A",3)

def test_divide_invalid_type():
    with pytest.raises(TypeError):
        divide(3,"r")

def test_divide_invalid_types():
    with pytest.raises(TypeError):
        divide("r","g")