from functools import wraps
import time

def timer_decorator(func):
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before execution")
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print("After execution")
        elapsed_time = end_time - start_time
        print("Time:", elapsed_time)
        return result
    
    return wrapper

def retry(times: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception:
                    if(attempt == times - 1):
                        raise        
        return wrapper
    
    return decorator


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        print(f"Positional arguments: {args}")
        print(f"Keyword arguments: {kwargs}")

        result = func(*args, **kwargs)

        print(f"Function result: {result}")

        return result

    return wrapper



count = 0

@retry(times=3)
def fetch_data():
    global count
    count += 1

    print("Attempt:", count)

    if count < 3:
        raise ValueError("Temporary failure")

    return "Data fetched successfully"


print(fetch_data())

@timer_decorator
def greet():
    print("Hello!")
    return "Completed"

result = greet()
print(result)

print(greet.__name__)
print(greet.__doc__)

@retry(times=3)
def fetch_data_with_url(url: str, retries: int = 1):
    print("URL:", url)
    print("Retries:", retries)
    return "Success"

print(fetch_data_with_url("https://example.com", retries=2))

@log_call
def calculate_expense(price: float, quantity: int, tax: float = 0):
    return (price * quantity) * (1 + tax / 100)


result = calculate_expense(100, 2, tax=18)
print("Final result:", result)