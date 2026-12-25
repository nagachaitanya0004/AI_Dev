from dataclasses import dataclass
from datetime import date

@dataclass
class Expense:
    category : str
    amount : float
    expense_date : date
    payment_method : str
    id : int | None = None
    description : str | None = None
