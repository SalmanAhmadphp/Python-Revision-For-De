# e. Write a program that asks the user for a series of numbers until they enter 0, and then prints the sum of all the numbers.


total = 0
n = int(input("Enter a number (0 to stop): "))

while n != 0:
    total += n
    n = int(input("Enter a number (0 to stop): "))

print("Sum of all numbers is:", total)

