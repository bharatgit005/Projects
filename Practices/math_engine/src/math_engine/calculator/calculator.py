class Calculator:
    def __init__(self, precision=2):
        self.precision = precision
        self.history = []
        self.last_answer = None


    def add(self, a, b):
        raw = a + b
        result = round(raw, self.precision)
        self.last_answer = result
        self.history.append(f"ADD {a} and {b} = {result}")
        # print(self.history)
        # print(self.last_answer)
        return result

    def sub(self, a, b):
        raw = a - b
        result = round(raw, self.precision)
        self.last_answer = result
        self.history.append(f"SUB {a} and {b} = {result}")
        return result
    
    def mul(self, a, b):
        raw = a * b
        result = round(raw, self.precision)
        self.last_answer = result
        self.history.append(f"MUL {a} and {b} = {result}")
        return result
    
    def div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("cannot divide by zero")
        raw = a / b
        result = round(raw, self.precision)
        self.last_answer = result
        self.history.append(f"DIV {a} and {b} = {result}")
        return result


    