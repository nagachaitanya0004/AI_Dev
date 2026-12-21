from dataclasses import dataclass

@dataclass(frozen=True)
class BankAccount:
    account_holder: str
    account_number: int
    balance: float
    
account1 = BankAccount("Naga", 101, 320.4)
account2 = BankAccount("Chay", 102, 632)

print(account1)
print(account2)

account1.balance = 123