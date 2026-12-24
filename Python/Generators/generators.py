import json
def generate_expenses():
    yield 100
    yield 200
    yield 300

expense = generate_expenses()
print(next(expense))
print(next(expense))
print(next(expense))

numbers = (x ** 2 for x in range(1, 6))
print(next(numbers))
print(next(numbers))
print(next(numbers))
print(next(numbers))
print(next(numbers))

def generate_expenses():
    print("Generating 100")
    yield 100

    print("Generating 200")
    yield 200

    print("Generating 300")
    yield 300


expenses = generate_expenses()

print("Generator created")
print(next(expenses))
print(next(expenses))

def expenses_json():
    with open("expenses.jsonl", "r") as file:
        for line in file:
            yield json.loads(line)

expenses1 = expenses_json()
print("Generator created")
for expen in expenses1:
    print("Category:", expen["category"])
    print("Amount:", expen["amount"])
    print("Payment method:", expen["payment_method"])
    
    

