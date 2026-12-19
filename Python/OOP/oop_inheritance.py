
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount
    
    def display(self):
        print("Category:", self.category)
        print("Amount:", self.amount)
        
class RecurringExpense(Expense):
    def __init__(self, category, amount, frequency):
        super().__init__(category, amount)
        self.frequency = frequency
    
    def display(self):
        super().display()
        print("Frequency:", self.frequency)

regularExpense = Expense("Food", 201)
recurringExpense = RecurringExpense("Travel", 332, "Weekly")

regularExpense.display()
recurringExpense.display()