
with open("expenses.txt", "w") as file:
    file.write("Food: 500\nTravel: 200\nBooks: 800")

with open("expenses.txt", "a") as file:
    file.write("\nShopping: 1200\nElectricity: 900")
    
with open("expenses.txt", "r") as file:
    first = file.readline()
    print(first)
    
with open("expenses.txt", "r") as file:
    lists = file.readlines()
    print(lists)

with open("expenses.txt", "r") as file:
    for line in file:
        print(line, end="")
        