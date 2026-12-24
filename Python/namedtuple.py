from collections import namedtuple

Expense = namedtuple("Expense", ["category", "amount"])
expense1 = Expense("Food", 100)

print(expense1)
print(expense1.category)
print(expense1.amount)