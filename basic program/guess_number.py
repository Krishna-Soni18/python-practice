"""Guess the number (1-20) game."""
import random

number = random.randint(1, 20)

try:
    guess = int(input("Guess a number (1-20): "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if guess == number:
    print("Correct!")
else:
    print("Wrong! The number was", number)
