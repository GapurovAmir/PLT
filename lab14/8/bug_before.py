def calculate(a, operator, b):
    # Initial defect: subtraction accidentally adds.
    if operator == "+":
        return a + b
    if operator == "-":
        return a + b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("division by zero")
        return a / b
    raise ValueError("unknown operator")
