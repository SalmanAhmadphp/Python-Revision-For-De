# b. Write a program that asks the user for their age and then prints whether they are a child, teenager, adult, or senior.
# (e.g., child: <13, teenager: 13-19, adult: 20-64, senior: 65+)


Age = int(input('Enter the age:'))

if Age<13:
    print("They are Children")

elif Age<=19:
    print("They are teenager")

elif Age>=20 and Age<=64:
    print("They are adult")

else:
    print("They are senior")