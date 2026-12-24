from collections import Counter

expenses = ["Food", "Travel", "Food", "Travel", "Shopping", "Travel"]

count = Counter(expenses)

print(count)
print(count.most_common(1))
print(sum(count.values()))
print(count.keys())
print(count.values())