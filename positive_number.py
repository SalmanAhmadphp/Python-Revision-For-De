# b. Write a program that asks the user for a number and then keeps asking until the user enters a positive number.

n = int(input("Enter a number: "))

while n <= 0:
    print("Number is not positive! Try again.")
    n = int(input("Enter a number: "))

print("You entered a positive number:", n)
