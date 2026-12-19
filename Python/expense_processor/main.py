import json, logging
from pathlib import Path

logging.basicConfig(
    filename="expense.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )

class InvalidExpenseError(Exception):
    pass

def load_expenses(file_path):
    obj = Path(file_path)
    try:
        with open(obj, "r") as file:
            contents = json.load(file)
            logging.info("Expenses loaded successfully")
            return contents
    except FileNotFoundError:
        logging.error("Error: File Not Found")
    except json.JSONDecodeError:
        logging.error("Error: Invalid JSON format")
        
def validate_expense(expense):
    if(not isinstance(expense, dict)):
        raise InvalidExpenseError("Expense must be a dictionary")
    required_fields = {"category", "amount", "payment_method"}
    missing_fields = required_fields - expense.keys()

    if(missing_fields):
        raise InvalidExpenseError("Missing Fields")
    if(not isinstance(expense["category"], str) or expense["category"].strip() == ""):
        raise InvalidExpenseError("Category must be not empty string")
    if(not isinstance(expense["amount"], (int, float)) or isinstance(expense["amount"], bool)):
        raise InvalidExpenseError("Amount must be an integer or float, but not Boolean")
    if(expense["amount"] <= 0):
        raise InvalidExpenseError("Amount must be greater than zero")
    if(not isinstance(expense["payment_method"] ,str) or expense["payment_method"].strip() == ""):
        raise InvalidExpenseError("Payment method must be a non-empty string")
    
    return True

def process_expenses(expenses):
    if(not isinstance(expenses, list)):
        logging.error("Expenses should be in list")
        return
    valid_count = 0
    invalid_count = 0
    total_amount = 0
    for expense in expenses:
        try:
            if(validate_expense(expense)):
                valid_count += 1
                total_amount += expense["amount"]
                logging.info("Valid expense: %s - %s", expense["category"], expense["amount"])
        except InvalidExpenseError as e:
            invalid_count += 1
            logging.error("Invalid expense: %s", e)
            
    
    print("Total expenses:", valid_count + invalid_count)
    print("Valid expenses:", valid_count)
    print("Invalid expenses:", invalid_count)
    print("Total valid amount:", total_amount)

expenses = load_expenses("expenses.json")    
    
if(expenses is not None):
    process_expenses(expenses)



