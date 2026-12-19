class Category:
    def __init__(self, name, description):
        self.name = name
        self.description = description
    
    def display(self):
        print("Name:", self.name)
        print("Description:", self.description)
    
    def __str__(self):
        return self.name

class Expense:
    def __init__(self, category, amount, payment_method):
        self.category = category
        if(amount <= 0):
            raise ValueError("Amount must be positive")
        self.amount = amount   
        self.payment_method = payment_method
        
    def display(self):
        print("Category Name:", self.category.name)
        print("Amount:", self.amount)
        print("Payment method:", self.payment_method)
    
    def __str__(self):
        return f"Expense(category = {self.category.name}, amount = {self.amount}, payment-method = {self.payment_method})"

class Wallet:
    def __init__(self):
        self.expenses = []
    
    def add_expense(self, expense):
        self.expenses.append(expense)
        
    def total_expenses(self):
        total = 0
        for expense in self.expenses:
            total += expense.amount
        return total
    
    def filter_by_category(self, category_name):
        result = []
        for expense in self.expenses:
            if(expense.category.name == category_name):
                result.append(expense)
        
        return result
    
    def __len__(self):
        return len(self.expenses)

food = Category("Food", "Daily food expenses")
travel = Category("Travel", "Transportation expenses")


print(food)
print(travel)

food.display()
travel.display()

expense1 = Expense(food, 250, "UPI")
expense2 = Expense(travel, 100, "Cash")

expense1.display()
expense2.display()

print(expense1)

try:
    expense3 = Expense(food, -100, "UPI")
except ValueError as e:
    print("Error:", e)


wallet = Wallet()

wallet.add_expense(expense1)
wallet.add_expense(expense2)

print(wallet.expenses)

print("Total:", wallet.total_expenses())

print(wallet.filter_by_category("Food"))
print(len(wallet))