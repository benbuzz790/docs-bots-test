def scale(values, factor=2.0):
    if factor == 0:
        raise ValueError("factor must not be zero")
    return [v * factor for v in values]
