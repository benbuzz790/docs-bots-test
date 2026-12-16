def retry(func, attempts=3, exceptions=(Exception,)):
    last = None
    for _ in range(attempts):
        try:
            return func()
        except exceptions as exc:
            last = exc
    raise last


def clamp(value, low, high):
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))
