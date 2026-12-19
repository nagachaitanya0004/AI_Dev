class Expense:
    currency = "INR"
    
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount
        
    def display(self):
        print("Category:", self.category)
        print("Amount:", self.amount)
        print("Currency:", self.currency)
        
    @classmethod
    def change_currency(cls, new_currency):
        cls.currency = new_currency
    
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0
    
    
expense1 = Expense("Travel", 230)
expense2 = Expense("Stay", 342)
Expense.change_currency("USD")
expense1.display()
expense2.display()
if(Expense.is_valid_amount(-10)):
    print("Valid amount")
else:
    print("Invalid amount")