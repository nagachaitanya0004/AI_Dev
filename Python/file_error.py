
try:
    with open("monthly_expenses.txt", "r") as file:
        for line in file:
            print(line, end="")
except FileNotFoundError:
    print("Error: Monthly expenses file not found.")