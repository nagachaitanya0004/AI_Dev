from dataclasses import dataclass, field

@dataclass
class Wallet:
    owner: str
    wallet_id: str = field(repr=False, compare=False)
    expenses: list = field(default_factory=list)


wallet1 = Wallet("Naga", "W01")
wallet2 = Wallet("Chay", "W04")

wallet1.expenses.append(100)

print(wallet1.expenses)
print(wallet2.expenses)
print(wallet1.expenses is wallet2.expenses)