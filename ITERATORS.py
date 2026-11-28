# # 1. Convert an Iterable into an Iterator
# list  = [1,2,4,5]
# iter1 = iter(list)

# print(next(iter1))
# print(next(iter1))
# print(next(iter1))
# print(next(iter1))

# # 2. Manually Iterate Through a Tuple
# numbers = (10, 20, 30, 40, 50)
# iterator1 = iter(numbers)

# while True:
#     try:
#         value = next(iterator1)
#         print(value)

#     except StopIteration:
#         break
# # 3. Understand Iterator Exhaustion
# data = ["Python", "Java", "C++"]

# def exhaustion(data):
#     iterator = iter(data)

#     for i in range(4):
#         try:
#             value = next(iterator)
#             print(value)

#         except StopIteration:
#             print("Iterator exhausted!")
#             break

# exhaustion(data)

# #  4. Reuse an Iterable
# # Create two separate iterators from the same list.
# # Demonstrate that advancing one iterator does not affect the position of the other.

# numbers = [1, 2, 3, 4, 5]
# def two_iterator(numbers):
#     iterator1 = iter(numbers)
#     iterator2 = iter(numbers)

#     print(next(iterator1))
#     print(next(iterator1))
#     print(next(iterator2))

# two_iterator(numbers)

# # 5 Iterator vs Iterable

# objects = {
#     "list": [1, 2, 3],
#     "tuple": (1, 2, 3),
#     "string": "Python",
#     "set": {1, 2, 3},
#     "dictionary": {"a": 1, "b": 2},
#     "range": range(5)
# }

# for name, obj in objects.items():

#     print(f"\nObject: {name}")
#     # hasattr means has attribute
#     print("Iterable:", hasattr(obj, "__iter__"))

#     print("Iterator:", hasattr(obj, "__next__"))


# # 6. Create a Custom Iterator for Even Numbers
# import numpy as np
# def even_iterator():
#     a = np.arange(1,21)
#     even = iter(x for x in a if x % 2 ==0)
#     for value in even:
#         print(value)
# even_iterator()

# # iterator way
# import numpy as np

# def even_iterator():
#     numbers = np.arange(2, 21, 2)

#     iterator = iter(numbers)

#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))
#     print(next(iterator))

# even_iterator()

# # lsit compresion

# import numpy as np
# def even_iterator():
#     a = np.arange(1,21)
#     even = [int(x) for x in a if x % 2 ==0]
#     print(even)
# even_iterator()

# # 7. Create an Iterator for Odd Numbers
# # Create a custom iterator that produces odd numbers from 1 to 15.
# # Once all numbers are returned, it should properly signal that iteration has finished.
# # iterator way
# import numpy as np
# def odd_iterator():
#     a = np.arange(1,21)
#     odd = iter(x for x in a if x % 2 !=0)
#     for value in odd:
#         print(value)
# even_iterator()


# # 8. Iterate Through a String Character by Character
# word = "ITERATOR"
# def iter_string(word):
#     iterator1 = iter(word)
#     for alph in range(len(word)):
        
#         print(next(iterator1))

# iter_string(word)

# # optimized and manually
# word = "ITERATOR"

# def iter_string(word):
#     iterator1 = iter(word)

#     while True:
#         try:
#             alphabet = next(iterator1)
#             print(alphabet)

#         except StopIteration:
#             break

# iter_string(word)


# # 9 Iterate Through Dictionary Keys and Values

# student = {
#     "name": "Rahul",
#     "age": 25,
#     "department": "Computer Science",
#     "marks": 85
# }


# def dict_iter(student):
#     iterator = iter(student)

#     while True:
#         try:
#             key = next(iterator)
#             value = student[key]

#             print(f"Key: {key} | {value}")

#         except StopIteration:
#             break


# dict_iter(student)

# # 10. Create an Iterator That Skips Elements
# nums = [10, 20, 30, 40, 50, 60, 70, 80]
# iterator = iter(nums)
# def skip_iter(nums):
#     while True:
#         try:
#             value = next(iterator)
#             if value % 2 != 0:
#                 continue
#             print(value)
#         except StopIteration:
#                 break
            
# skip_iter(nums)

# # 11 Build a count iterator 
# class Countdown:

#     def __init__(self, n):
#         self.n = n

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.n > 0:
#             current = self.n
#             self.n -= 1
#             return current
#         else:
#             raise StopIteration


# countdown = Countdown(5)

# for num in countdown:
#     print(num)

# countdown = Countdown(5)

# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))
# print(next(countdown))


# #12 Create a Range-Like Iterator
# class MyRange:
#     def __init__(self,start,stop):
#         self.start = start
#         self.stop = stop
#         self.current = start
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.current < self.stop:
#             value = self.current
#             self.current += 1
#             return value
#         else:
#             raise StopIteration

# numbers = MyRange(2,10)
# for num in numbers:
#     print(num)

# 13. Create a Multiplication Table Iterator
# class MultiplicationTable:
#     def __init__(self,n):
#         self.n = n
#         self.current = 1

#     def __iter__(self):
#         return self
#     def __next__(self):
#             if self.current <= 10:
#                 value = self.n * self.current
#                 return value
#             else:
#                 raise StopIteration
# table = MultiplicationTable(5)

# print(next(table))

# 14. Create a Fibonacci Iterator

class Fibonacchi:
    def __init__(self,n):
        self.n = n
        self.current = 0
        self.previous = 1
        self.count = 0
    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.n:
            value = self.current

            next_number = self.current + self.previous

            self.previous = self.current 
            self.current = next_number
            self.count +=1
            return value
        else:
            raise StopIteration
fib = Fibonacchi(10)
for num in fib:
    print(num)

# 15. Create a Sentence Word Iterator
sentence = "Python iterators are powerful"
def WordIterator(sentence):
    sentence = sentence.split()
    for i in sentence:
        yield i

for word in WordIterator(sentence):
    print(word)

# 16 Create an Infinite Iterator
# 1-option
from itertools import islice

def infinite_iterator():
    num = 0

    while True:
        yield num
        num += 1


numbers = infinite_iterator()

for num in numbers:
    print(num)

    if num == 10:
        break
# 17 Create a File Line Iterator
# Create a custom iterator that reads a text file line by line.
# Requirements:
# - Open a text file.
# - Return one line at a time.
# - Do not read the entire file into memory.
# - Automatically stop when the file reaches the end.
# - Properly handle file closure.
class FileLineIerator:
    def __init__(self,filename):
        self.file = open("complexity.py", "r")
    def __iter__(self):
        return self
    def __next__(self):
        line = self.file.readline()
        if line:
            return line.strip()
        else:
            self.file.close()
            raise StopIteration
file_iterator  = FileLineIerator("complexity.py")
# Read the file line by line
for line in file_iterator:
    print(line)

# 18. Create an Iterator That Filters Data
# Create a custom iterator that takes a list of numbers and returns only numbers divisible by 3.
numbers = [2, 3, 6, 8, 9, 12, 15, 17, 18]
def filter_numbers(number):
    for i in number:
        if i % 3 == 0:
            yield i

result = filter_numbers(numbers)
for num in result:
    print(num)

    