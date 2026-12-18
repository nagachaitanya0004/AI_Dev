name = input("Enter your name: ")

match name:
    case "Chaitanya" | "Chaitu" | "Naga":
        print("Vizag")
    case "Alice":
        print("World")
    case _:
        print("Unknown")