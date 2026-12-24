
class ExpenseIterator:
    def __init__(self, expense):
        self.expense = expense
        self.index = 0
        
    def __iter__(self):
        return self
    
    def __next__(self):
        if(self.index >= len(self.expense)):
            raise StopIteration
        self.index += 1
        return self.expense[self.index-1]
    

    
expenses = [100, 300, 230, 120, 321]

iterator = ExpenseIterator(expenses)

print(next(iterator))
print(next(iterator))

for expense in iterator:
    print(expense)

