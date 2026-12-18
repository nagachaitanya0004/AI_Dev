def calculate_expense(price, quantity, tax=0):
    subtotal = price * quantity
    total_expense = subtotal + (tax * subtotal)/100
    return total_expense

def expense_summary(*args, **kwargs):   # *args -> multiple positional args as tuple, **kwargs -> multiple keyword args as dict
    total = sum(args)
    print("Total expenses:", total)
    for key, value in kwargs.items():
        print(f"{key} : {value}")

def main():
    print(calculate_expense(100, 4, 18)) # positional arguments
    print(calculate_expense(quantity=5, price=200)) # keyword arguments
    
    expense_summary(100, 200, 300)
    expense_summary(500, 250, 100,
                    category="Food",
                    month="December",
                    payment_method="UPI",
                    year=2026
                )
    
main()