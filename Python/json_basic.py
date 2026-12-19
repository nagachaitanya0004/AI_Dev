import json

expense = {
    "category" : "Food",
    "amount" : 100,
    "payment-method" : "UPI",
    "paid" : True
}

jstr = json.dumps(expense)
print(jstr)

obj = json.loads(jstr)
print(obj)
print(type(obj))