class Counter:
    def __init__(self, start=0):
        self.value = start

    def increment(self, step=1):
        self.value += step
        return self.value

    def reset(self):
        old, self.value = self.value, 0
        return old


def retry(func, attempts=3, exceptions=(Exception,)):
    last = None
    for _ in range(attempts):
        try:
            return func()
        except exceptions as exc:
            last = exc
    raise last
