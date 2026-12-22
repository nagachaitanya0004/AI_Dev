class InvalidExpenseError(Exception):
    pass

def validate_expense(expense):
    if(not isinstance(expense, dict)):
        raise InvalidExpenseError("Expense must be a dictionary")
    required_fields = {"category", "amount", "payment_method"}
    missing_fields = required_fields - expense.keys()

    if(missing_fields):
        raise InvalidExpenseError("Missing Fields")
    if(not isinstance(expense["category"], str) or expense["category"].strip() == ""):
        raise InvalidExpenseError("Category must be a non-empty string")
    if(not isinstance(expense["amount"], (int, float)) or isinstance(expense["amount"], bool)):
        raise InvalidExpenseError("Amount must be an integer or float, but not Boolean")
    if(expense["amount"] <= 0):
        raise InvalidExpenseError("Amount must be greater than zero")
    if(not isinstance(expense["payment_method"] ,str) or expense["payment_method"].strip() == ""):
        raise InvalidExpenseError("Payment method must be a non-empty string")
    
    return True
