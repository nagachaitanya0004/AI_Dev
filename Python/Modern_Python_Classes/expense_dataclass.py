from dataclasses import dataclass, InitVar, field

@dataclass
class Expense:
    category: str
    payment_method: str
    initial_amount: InitVar[int | float]
    _amount: float = field(init=False, repr=False)
    
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self, value):
        if(not isinstance(value, (int, float)) or isinstance(value, bool)):
            raise ValueError("Amount must be only numeric")
        if(value <= 0):
            raise ValueError("Amount must be positive")
        self._amount = value
        
    def __post_init__(self, initial_amount):
        self.amount = initial_amount
        
expense1 = Expense("Food", "UPI", 500)
print(expense1)
print(expense1.amount)
expense1.amount = 700
print(expense1.amount)
try:
    expense1.amount = -100
except ValueError as e:
    print("Error:", e)

try:
    expense1.amount = "300"
except ValueError as e:
    print("Error:", e)