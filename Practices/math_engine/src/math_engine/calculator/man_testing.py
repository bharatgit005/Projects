from math_engine.calculator.calculator import Calculator

calc = Calculator(precision = 4)

print(calc.add(10, 20))
print(calc.sub(50, 17))
print(calc.mul(3, 4))
print(calc.div(9, 2))

print("History:", calc.history)
print("Last answer:", calc.last_answer)