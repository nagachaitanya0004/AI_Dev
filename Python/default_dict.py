from collections import defaultdict

expense = defaultdict(list)
expense["Food"].append(200)
expense["Travel"].append(422)
expense["Shopping"].append(534)
expense["Food"].append(54)

print(expense)

expense1 = defaultdict(int)
expense1["Food"] += 1
expense1["Travel"] += 1
expense1["Food"] += 1

print(expense1)