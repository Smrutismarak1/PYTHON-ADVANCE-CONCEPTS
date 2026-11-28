#1 SQUARE ROOT
import math
number = 25
result = math.sqrt(number)
print(result)

#2 pow() power
print(math.pow(2,3))


# 3 celi() - Rounds a number upwards to the nearest integer

print(math.ceil(4.2))
print(math.ceil(4.8))
print(math.ceil(-4.2))

# 4 floor() , Rounds a number downwards to the nearest integer

print(math.floor(4.8))
print(math.floor(4.2))
print(math.floor(-4.2))

# 5 Factorial , factorial means mulitplying a number by all positive integers below it.
print(math.factorial(5))

# 6 gcd()- greatest common divisor (Finds the largest number
# that divides two integers without leaving a remainder)

print(math.gcd(12,18))

# 7 log() – Logarithm
# Logarithms are usefull in mathematics, statistics and machine learning
print(math.log(10))
print(math.log10(100))
print(math.log2(3))


# module one practice question
# Q1-Calculate the square root of 144 using the math library.
num = 144
print(math.sqrt(num))

# Q2 Calculate 3 raised to the power 5 using math
print(math.pow(3,5))

# Q3 Round 8.25 upwards to the nearest integer.
print(math.ceil(8.25))

# Q4. Round 9.85 downwards to the nearest integer.
print(math.floor(9.85))

#  Q5. Calculate the factorial of 6.
print(math.factorial(6))

# Q6. Find the GCD of 48 and 60.
print(math.gcd(48,60))

# Q7. Calculate log base 10 of 1000.
print(math.log10(1000))

# Q8. Calculate the Euclidean distance between (1, 2) and (4, 6).

x1,y1 = 1,2
x2,y2 = 4,6
distance = (math.sqrt(x2-x1)**2 +(y2-y1)**2)

print(distance)

