import time



NUM_TRIALS = 20


class Benchmarker:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        start = time.perf_counter()
        for _ in range(NUM_TRIALS):
            self.func(*args, **kwargs)
        average_time = (time.perf_counter() - start) / NUM_TRIALS
        print(f"Average {average_time:.6f}s to execute: {self.func.__name__}.")
        return average_time
