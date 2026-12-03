# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 40

start = int(input("Enter start: "))
end = int(input("Enter end: "))
for n in range(start, end + 1):
    if n > 1:
        prime = True
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break
        if prime:
            print(n)
