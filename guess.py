import random

number = random.randint(1,25)
print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 25. Try to guess it!")
Guess = int(input("Enter your guess: "))
if Guess < number:
    print("Too low! Try again.")
elif Guess > number:
    print("Too high! Try again.")
else:
    print("Congratulations! You guessed the correct number:", number)
 