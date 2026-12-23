from typing import Callable
def calculate_expense(price: float, quantity: int) -> float:
    return price * quantity

def is_valid_expense(amount: float) -> bool:
    return amount > 0

def display_expense(category: str) -> None:
    print(category)
    
def calculate_total(expenses: list[float]) -> float:
    return sum(expenses)

def get_expense(expense: dict[str, float], category: str) -> float:
    return expense[category]

def add_expense(expenses: list[float], amount: float) -> None:
    expenses.append(amount)
    
def find_expense(expense: dict[str, float], category: str) -> float | None:
    return expense.get(category)

def calculate_discount(amount: int | float, discount: int | float) -> float:
    discount_amount = (amount * discount) / 100
    return amount - discount_amount

def is_valid_category(category: str) -> bool:
    if(category.strip() == ""):
        return False
    return True

def execute(func: Callable[[str], bool], category: str) -> bool:
    return func(category)


expenses = [100.0, 200.0, 300.0]

expense = {
    "Food": 500.0,
    "Travel": 200.0
}
    
print(execute(is_valid_category, "Food"))
print(execute(is_valid_category, ""))
print(execute(is_valid_category, "   "))
    
