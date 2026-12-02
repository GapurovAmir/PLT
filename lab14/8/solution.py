def calculate(a, operator, b):
    """Calculate a op b for +, -, *, /."""
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("a must be a number")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise ValueError("b must be a number")
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("division by zero")
        return a / b
    raise ValueError("unknown operator")
