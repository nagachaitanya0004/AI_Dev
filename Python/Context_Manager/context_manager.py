from contextlib import contextmanager

class FileManager:
    def __enter__(self):
        print("Entering context")
    
    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")
        print(exc_type)
        print(exc_value)
        print(traceback)
        return True


@contextmanager
def my_context():
    print("Entering context")
    try:
        yield
    finally:
        print("Exiting context")
    

with FileManager():
    print("Inside context")
    raise ValueError("Something went wrong")

with my_context():
    print("Inside context")
    raise ValueError("Testing context manager")