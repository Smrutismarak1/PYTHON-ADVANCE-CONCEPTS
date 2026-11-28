# #1  manual iteration
# numberes = [10,20,30,40,50]
# iterator = iter(numberes)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# #2 Handle Iterator Exhaustion
# languges = ["Python","Java","C++"]
# iterator = iter(languges)
# while True:
#     try:
#         value = next(iterator)
#         print(value)
#     except StopIteration:
#         print("iterator exhausted")
#         break

# # Q3 Two Independent Iterators
numberes = [1,2,3,4,5]
iterator1 = iter(numberes)
iterator2 = iter(numberes)

print(next(iterator1))
print(next(iterator1))


print(next(iterator2))


print(next(iterator1))
print(next(iterator2))

# Q4. Iterable vs Iterator Checker
data = [
    [1,2,3],
    (4,5,6),
    "python",
    {1,2,3},
    {"a":1,"b":2},
    range(5)
]
for item in data:
    iterator = iter(item)
    print("object:",item)
    print("Iterable:",hasattr(item,"__item__"))
    print("Iterable:",hasattr(item,"__next__"))
    print("created iteration:",hasattr(iterator,"__next__"))
    print("-"*30)

# Q5. Iterate Through a String
word = "ITERATOR"
iterator = iter(word)
while True:
    try:
        character = next(iterator)
        print(character)
    except StopIteration:
        break

# Q21. Alternate Between Two Iterators

list1 = [1, 3, 5, 7, 9]
list2 = [2, 4, 6, 8, 10]


# ADVANCE CODE QUESTIONS 
# Q7. Create a Peekable Iterator
class PeekableIterator:

    def __init__(self,data):
        self.iterator = iter(data)
        self.buffer = None
        self.has_buffer = False
    def __iter__(self):
        return self
    def peek(self):
        if not self.has_buffer:
            self.buffer = next(self.iterator)
            self.has_buffer = True
        return self.buffer
    def __next__(self):
        if self.has_buffer:
            value = self.buffer
            self.buffer = None
            self.has_buffer = False
            return value
        return next(self.iterator)
    
it = PeekableIterator([10, 20, 30, 40])

print(it.peek())
print(next(it))
print(next(it))
print(it.peek())
print(next(it))


# Q8. Create an Iterator That Supports push_back()
class PushBackIterator:
    def __init__(self,data):
        self.iterator = iter(data)
        self.buffer = []
    def __iter__(self):
        return self

    def push_back(self,value):
        self.buffer.append(value)
    def __next__(self):
        if self.buffer:
            return self.buffer.pop()
        return next(self.iterator)
    
it = PushBackIterator([10,20,30])

print(next(it))
it.push_back(10)

print(next(it))
print(next(it))


# Q9. Create an Iterator That Skips Duplicate Consecutive Values

class ConsecutiveUniqueIterator:
    def __init__(self,data):
        self.iterator = iter(data)
        self.previous = object()
    def __iter__(self):
        return self
    def __next__(self):
        while True:
            value = next(self.iterator)
            if value != self.previous:
                self.previous = value

                return value
data = [1, 1, 1, 2, 2, 3, 3, 3, 4, 1, 1]

it = ConsecutiveUniqueIterator(data)

print(list(it))