from dataclasses import dataclass

@dataclass
class Expense:
    category: str
    amount: float
    payment_method: str


expense1 = Expense("Food", 200, "UPI")
expense2 = Expense("Travel", 230, "Card")
print(expense1)
print(expense2)
print(expense1 == expense2)
print(expense2.amount)
print(expense1.payment_method)