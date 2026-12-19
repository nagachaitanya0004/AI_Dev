from pathlib import Path
obj = Path("monthly_expenses.txt")
if(obj.exists()):
    print("Obj exists")
else:
    print("Obj not exists")
if(obj.is_file()):
    print("File")
else:
    print("Not File")
