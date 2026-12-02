def rectangle_area(a, b):
    """Return rectangle area for two positive numeric sides."""
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("a must be a number")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise ValueError("b must be a number")
    if a <= 0 or b <= 0:
        raise ValueError("sides must be positive")
    return a * b
