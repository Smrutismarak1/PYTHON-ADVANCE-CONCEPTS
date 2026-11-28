# # GENERATOR
# # 5. A real-life example: Online food delivery

# def process_order():

#     orders = [
#         "order01","order02","order03","order04"
#     ]

#     for order in orders:
#         yield order

# delivery = process_order()
# print(next(delivery))
# print(next(delivery))
# print(next(delivery))

# # how generator is behaved if there is nothing to return
# # it throws a error at the end
# def numbers():
#      yield 10
#      yield 20
# result = numbers()

# print(next(result))
# print(next(result))
# print(next(result))

# # with exception we can handel it more efficiently
# def numbers():
#      yield 10
#      yield 20
# result = numbers()


# try :
#     print(next(result))
#     print(next(result))
#     print(next(result))
# except StopIteration:
#     print("Generator has finished") 


# # list and generator approch
# def get_numbers():
#     return [1, 2, 3, 4, 5]

# result = get_numbers()

# print(result)

# def get_numbers():
#     for i in range(1,6):
#         yield i
# result = get_numbers()
# for num in result:
#     print(num)

# # practice questions from level 1
# # create a generator that produces number from 1-10

# def numbers():

#     for i in range(1,11):
#         yield i

# result = numbers()
# for num in result:
#     print(num)

# # Q2. Create a generator that produces only odd numbers from 1 to 20.

# def numbers():

#     for i in range(1,21,2):
#         yield i

# result = numbers()
# for num in result:
#     print(num)


# # Q3. Create a generator that produces the square of numbers from 1 to 5.
# def numbers():

#     for i in range(1,6):
#         yield i*i

# result = numbers()
# for num in result:
#     print(num)


# # Q10. Create a generator that produces orders one at a time from a list of 100 orders
# orders = [
#     {"id": 1, "customer": "Rahul", "product": "Laptop", "price": 50000},
#     {"id": 2, "customer": "Amit", "product": "Mobile", "price": 20000},
#     {"id": 3, "customer": "Priya", "product": "Headphones", "price": 2000},
#     {"id": 4, "customer": "John", "product": "Keyboard", "price": 1500},
#     {"id": 5, "customer": "Sam", "product": "Mouse", "price": 500}
# ]
# def  generate_orders(orders):

#     for order in orders:

#         yield order

# result =  generate_orders(orders)

# for order in result:

#     print(order)







# ## levle 2 generator expresion and list compreshension
# # e.g normal list comprehension
# squares = [x**2 for x in range(1,6)]
# print(squares)

# # e.g of a generator expresion
# squares = (x**2 for x in range(1,6))
# print(squares)

# # generator exprsion with condition
# even_number = (x for x in range(1,11) if x%2 == 0)

# for num in even_number:
#     print(num)


# # what happens when the generator is exhausted
# # gives a error
# def numbers():
#     yield 10
#     yield 20

# result = numbers()

# print(next(result))
# print(next(result))
# print(next(result))

# # to negelect this we can use tr and except like this

# def numbers():
#     yield 10
#     yield 20

# result = numbers()
# try :
#     print(next(result))
#     print(next(result))
#     print(next(result))
# except:
#     print("generator is exhausted")

# # or we can use a default value to it
# def numbers():
#     yield 10
#     yield 20

# result = numbers()

# print(next(result, "Finished"))
# print(next(result, "Finished"))
# print(next(result, "Finished"))
# print(next(result, "Finished"))


# # how does a for loop works with geneators

# def numbers():
#     yield 10
#     yield 20
#     yield 30
# # here we used the function numbere()
# for num in numbers():
#     print(num)

# # Eager evaluation and lazy evaluation
# # Eager evaluation
# # we use in list
# # def calculate_squares():
# #     result = []

# #     for i in range(1, 6):
# #         print("Calculating:", i)
# #         result.append(i ** 2)

# #     return result

# # numbers = calculate_squares()

# # print("Function completed")

# # lazy evaluation
# def calculate_squre():
#     for i in range(1,6):
#         print("calulating:",i)
#         yield i **2
# numbers = calculate_squre()
# print("Generator created")

# print(next(numbers))
# print(next(numbers))
# print(next(numbers))


# # Real world example with csv files
# import csv

# def read_customers(filename):

#     with open(filename, "r", newline="") as file:

#         reader = csv.DictReader(file)

#         for row in reader:
#             yield row


# customers = read_customers("customers.csv")

# for customer in customers:
#     print(customer)

# memory uses of lsit and a generator of a million
import sys

numbers_list = [x for x in range(1000000)]

numbers_generator = (x for x in range(1000000))

print("List memory:",
      sys.getsizeof(numbers_list))

print("Generator memory:",
      sys.getsizeof(numbers_generator))