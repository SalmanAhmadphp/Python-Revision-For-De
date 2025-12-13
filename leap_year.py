# d. Write a program that asks the user for a year and prints whether it is a leap year or not.

year = int(input("Enter the year:"))

if year%400 == 0:
    print(year,'is a leap year')

elif year%100 == 0 :
    print(year,"is not leap year")

elif year%4 == 0:
    print(year,"is a leap year")

 #all other years are not leap years
else:
    print(year,"is not a leap year")

