
class Expense:
    def __init__(self, category, amount, payment_method):
        self.category = category
        self.amount = amount
        self.payment_method = payment_method

expense1 = Expense("Food", 100, "UPI")
expense2 = Expense("Travel", 200, "Cash")

print(expense1.category)
print(expense1.amount)
print(expense1.payment_method)

print(expense2.category)
print(expense2.amount)
print(expense2.payment_method)