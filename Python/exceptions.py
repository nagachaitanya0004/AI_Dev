
class InvalidExpenseError(Exception):
    pass
try:
    expense = float(input("Enter the Expense amount: "))
    if(expense < 0):
        raise InvalidExpenseError
    print(expense)
except ValueError:
    print("Invalid expense amount. Please enter a number.")
except InvalidExpenseError:
    print("Invalid expense: amount cannot be negative")
else:
    print("Expense recorded successfully!")
finally:
    print("Expense processing completed.")