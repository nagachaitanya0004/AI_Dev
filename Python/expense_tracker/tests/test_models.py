from expense_tracker.models import validate_expense, InvalidExpenseError
import pytest

def test_valid_expense():
    valid_expense = {
        "category" : "Food",
        "amount" : 500,
        "payment_method" : "UPI"
        }
    result = validate_expense(valid_expense)
    assert result is True
    
def test_invalid_expense_amount():
    invalid_expense = {
        "category" : "Travel",
        "amount" : -500,
        "payment_method" : "Card"
        }
    with pytest.raises(InvalidExpenseError):
        validate_expense(invalid_expense)
        
def test_missing_expense_field():
    missing_fileds = {
        "category" : "Travel",
        "amount" : -500
    }
    with pytest.raises(InvalidExpenseError):
        validate_expense(missing_fileds)
        
def test_invalid_expense_category():
    invalid_category = {
        "category" : "",
        "amount" : -500,
        "payment_method" : "Card"
    }
    with pytest.raises(InvalidExpenseError):
        validate_expense(invalid_category)

def test_invalid_payment_method():
    invaild_payment = {
        "category" : "Travel",
        "amount" : -500,
        "payment_method" : ""
    }
    with pytest.raises(InvalidExpenseError):
        validate_expense(invaild_payment)
    
def test_invalid_expense_amount_type():
    invalid_amount = {
        "category" : "Travel",
        "amount" : "200",
        "payment_method" : "Card"
        }
    with pytest.raises(InvalidExpenseError):
        validate_expense(invalid_amount)
        
def test_invalid_expense_boolean_amount():
    invalid_boolean = {
        "category" : "Travel",
        "amount" : True,
        "payment_method" : "Card"
        }
    with pytest.raises(InvalidExpenseError):
        validate_expense(invalid_boolean)