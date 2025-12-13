# c. Write a program that prints the multiplication table (from 1 to 10) for a given number.

n = int(input("enter the number:"))

for i in range(1,10 + 1):
    print(n,'x',i,'=',n*i)