# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 24

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)
