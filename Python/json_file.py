import json

expenses = {
    "Food" : 100,
    "Travel" : 200,
    "Room" : 200,
}

with open("expenses.json", "w") as file:
    json.dump(expenses, file, indent=4)

with open("expenses.json", "r") as file:
    contents = json.load(file)
    print(contents)