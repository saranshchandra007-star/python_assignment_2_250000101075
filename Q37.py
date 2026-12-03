# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 37

number = abs(int(input("Enter an integer: ")))
count = 1 if number == 0 else 0
while number > 0:
    count += 1
    number //= 10
print("Number of digits:", count)
