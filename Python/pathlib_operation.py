from pathlib import Path

obj = Path("monthly_expenses.txt")
obj.write_text("Food : 100\nRoom : 200\nTravel : 50")
if(obj.is_file()):
    print("File exists")
else:
    print("File not exists")

contents = obj.read_text()
print(contents)

