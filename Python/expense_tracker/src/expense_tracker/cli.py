import logging
from .models import validate_expense, InvalidExpenseError
from .storage import load_expenses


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
            
def main():
    logging.basicConfig(
        filename="expense.log",
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    expenses = load_expenses("expenses.json")
    if(expenses is not None):
        process_expenses(expenses)

if __name__ == "__main__":
    main()
