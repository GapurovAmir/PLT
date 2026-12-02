def rectangle_area(a, b):
    # Initial defect: adds the sides instead of multiplying them.
    if a <= 0 or b <= 0:
        raise ValueError("sides must be positive")
    return a + b
