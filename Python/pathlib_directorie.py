from pathlib import Path

obj = Path("data/expenses/monthly_expenses.txt")

obj.parent.mkdir(parents=True , exist_ok=True)
obj.write_text("Food : 100\nRoom : 200\nTravel : 50")

contents = obj.read_text()
print(contents)

if(obj.is_file()):
    print("File exists")
else:
    print("File not exists")