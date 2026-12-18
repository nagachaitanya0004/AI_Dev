total = 1000

def calculate():
    total = 500

    def update():
        nonlocal total
        total = 200
        print("Inside update:", total)

    update()
    print("Inside calculate:", total)

calculate()
print("Global total:", total)

expenses = [
    {"category": "Food", "amount": 500},
    {"category": "Travel", "amount": 200},
    {"category": "Books", "amount": 800},
    {"category": "Food", "amount": 300}
]

sorted_expense = sorted(expenses, key=lambda x: x["amount"])
for item in sorted_expense:
    print(f"{item["category"]} : {item["amount"]}")


    

