
class Expense:
    currency = "INR"
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount
        
expense1 = Expense("Food", 200)
expense2 = Expense("Room", 230)

expense1.currency = "USD"

print(expense1.category)
print(expense1.amount)
print(expense1.currency)

print(expense2.category)
print(expense2.amount)
print(expense2.currency)

print(Expense.currency)
    