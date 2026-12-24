from contextlib import contextmanager
import time


@contextmanager
def timer():
    start_time = time.perf_counter()
    try:
        yield
    finally:
        print("Execution done")
        end_time = time.perf_counter()
        elapsed_time = end_time - start_time
        print("Time taken:", elapsed_time)
    
    
with timer():
    total = sum(range(1_000_000))
    raise ValueError("Testing cleanup")