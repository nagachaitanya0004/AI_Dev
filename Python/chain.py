from itertools import chain

food_expenses = [202, 32, 43, 13]
travel_expenses = [434, 243]

iterator = chain(food_expenses, travel_expenses)

for i in iterator:
    print(i)