# c. Write a program that simulates a simple guessing game. The program should generate a random number between 1 and 10 and then let the user guess until they get it right.

import random

# Random number generate karo 1 se 10 ke beech
number = random.randint(1, 10)

guess = 0  # initial guess

while guess != number:
    guess = int(input("Guess the number between 1 and 10: "))
    
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed it right.")

