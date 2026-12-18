students = [
    {"name" : "Naga", "city": "Vizag", "age": 25},
    {"name" : "Chay", "city": "Hyderabad", "age": 30},
    {"name" : "Chaitanya", "city": None, "age": 28}
]

for s in students:
    print(s["name"], s["city"], s["age"], sep=", ")