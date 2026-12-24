from collections import deque

expenses = deque([232, 322, 143])
expenses.append(1000)
expenses.appendleft(2)

print(expenses)

print(expenses.pop())
print(expenses.popleft())

print(expenses)