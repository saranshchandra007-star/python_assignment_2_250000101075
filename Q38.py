# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 38

number = abs(int(input("Enter an integer: ")))
total = 0
while number > 0:
    total += number % 10
    number //= 10
print("Sum of digits:", total)
