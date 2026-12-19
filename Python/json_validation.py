import json

class InvalidExpenseError(Exception):
    pass

expense = {
    "category": "Food",
    "amount": -500,
    "payment_method": "UPI"
}

with open("expense_validation.json", "w") as file:
    json.dump(expense, file, indent=4)

try:
    with open("expense_validation.json", "r") as file:
        try:
            contents = json.load(file)
            try:
                required_fields = {"category", "amount", "payment_method"}
                missing_fields = required_fields - contents.keys()
                if(missing_fields):
                    raise InvalidExpenseError("Missing some of the required fields")
                if(not isinstance(contents["category"], str)):
                    raise InvalidExpenseError("Category must be in string")
                if(not isinstance(contents["amount"], (int, float)) or isinstance(contents["amount"], bool)):
                    raise InvalidExpenseError("Amount should be in numerical")
                if(contents["amount"] <= 0):
                    raise InvalidExpenseError("Amount must be greater than zero.")
                if(not isinstance(contents["payment_method"], str)):
                    raise InvalidExpenseError("Payment method to be in string")
                
                print(contents)
            except InvalidExpenseError as e:
                print("Error:", e)
        except json.JSONDecodeError:
            print("Error: Invalid JSON format") 
except FileNotFoundError:
    print("Error: File does not exist")