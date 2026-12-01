from time import perf_counter


class ContextTimer:
    def __init__(self, threshold: float = 3):
        self.threshold = threshold
        self.duration = 0.0

    def __enter__(self) -> ContextTimer:
        self.start = perf_counter()
        return self

    def __exit__(self, *exc_info) -> None:
        self.duration = perf_counter() - self.start
        if self.duration > self.threshold:
            print(f'duration: {self.duration:.02f}s')
