
# Write a program that asks the user for a temperature and then asks whether it is in Celsius or Fahrenheit.
# Convert the temperature to the other unit and print the result.

temp = float(input("enter the temp:"))
unit = input("is the temperature in celsius or Fahrenheit? (C/F):")

if unit.upper() == 'C':
    F = (temp * 9/5) + 32
    print('Temp in Fahrenheit',round(F))

elif unit.upper() == 'F':
    C = (temp - 32) * 5/9
    print("Temp in Celsius",round(C))

else:
    print("Please type C or F.")