# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 30

units = float(input("Enter electricity units: "))
if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = 100 * 1.5 + (units - 100) * 2
else:
    bill = 100 * 1.5 + 100 * 2 + (units - 200) * 3
print("Electricity bill: Rs.", bill)
