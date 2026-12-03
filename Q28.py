# Saransh Chandra | Roll No.: 250000101075 | B.Tech CSE, Section B
# Assignment 2 - Question 28

character = input("Enter an alphabet: ").lower()
if len(character) == 1 and character.isalpha():
    if character in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter one alphabet.")
