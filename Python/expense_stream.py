import json
from collections import Counter

def read_expenses():
    with open("expenses.jsonl", "r") as file:
        for line in file:
            yield json.loads(line)
            
    
for expense in read_expenses():
    print(expense)

counter = Counter(x["category"] for x in read_expenses())
print(counter)