
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount
        
    def __str__(self):
        return f"{self.category} : ₹{self.amount}"
    
    def __repr__(self):
        return f"Expense(category = {self.category!r}, amount = {self.amount!r})"
    
    def __eq__(self, other):
        if(not isinstance(other, Expense)):
            return NotImplemented
        
        return self.category == other.category and self.amount == other.amount
    
    def __lt__(self, other):
        if(not isinstance(other, Expense)):
            return NotImplemented
        
        return self.amount < other.amount
    
class Wallet:
    def __init__(self, expenses):
        self.expenses = expenses
        
    def __len__(self):
        return len(self.expenses)
    
    
    
expense1 = Expense("Food", 120)
expense2 = Expense("Food", 120)
expense3 = Expense("Travel", 20)
print(expense1)
print(repr(expense1))

print(expense1 == expense2)
print(expense1 < expense3)

wallet = Wallet([expense1, expense2, expense3])
print(len(wallet))
print(sorted(wallet.expenses))