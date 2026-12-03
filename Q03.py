# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 03

a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))
if b != 0:
    quotient = a // b
    remainder = a - quotient * b
    print("Remainder:", remainder)
else:
    print("Division by zero is not allowed.")
