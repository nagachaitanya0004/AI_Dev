from itertools import groupby

expenses = (
    ["Food", 203],
    ["Food", 34],
    ["Food", 54],
    ["Travel", 532]
)

for category, group in groupby(expenses, key=lambda x:x[0]):
    print(category, list(group))