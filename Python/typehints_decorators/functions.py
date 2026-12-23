
def greet():
    print("Hello!")
    
    
def create_greeter(name):
    def greet_inner():
        print(f"Hello, {name}")
    
    return greet_inner


def create_counter():
    count = 0
    
    def increment():
        nonlocal count
        count += 1
        print(count)
    
    return increment
    
say_hello = greet
say_hello()

print(greet is say_hello)

greeter1 = create_greeter("Naga")
greeter2 = create_greeter("Chaitanya")

greeter1()
greeter2()

counter = create_counter()

counter()
counter()
counter()