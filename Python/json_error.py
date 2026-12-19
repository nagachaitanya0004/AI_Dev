import json

with open("broken.json", "r") as file:
    try:
        contents = json.load(file)
    except json.JSONDecodeError:
        print("Error: Invalid JSON format")
    except FileNotFoundError:
        print("Error: File does not exist")

        