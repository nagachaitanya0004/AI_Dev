def add_expense(amount, expenses=None):
    if expenses is None:
        expenses = []
    expenses.append(amount)
    return expenses


print(add_expense(100))
print(add_expense(200))
print(add_expense(300))

my_expenses = [500]
print(add_expense(100, my_expenses))
print(my_expenses)