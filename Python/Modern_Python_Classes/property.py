

class Expense:
    def __init__(self, amount):
        self.amount = amount
        
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self, value):
        if(not isinstance(value, (int, float)) or isinstance(value, bool)):
            raise ValueError("Amount must be only numeric")
        if(value <= 0):
            raise ValueError("Amount must be positive")
        self._amount = value
    
expense = Expense(500)
expense.amount = 10
print(expense.amount)
print(expense._amount)
