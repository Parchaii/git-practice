import random

number = random.randint(1, 20)
print("Welcome to the Number Guessing Game!")
print("Press s to start the game or q to quit.")

print("The number is greater than 10." if number > 10 else "The number is not greater than 10.")


choice = input("Enter your choice (s/q): ").lower()
if choice == 's':
    print("Game started! Try to guess the number.")
elif choice == 'q':
        print("Exiting the game. Goodbye!")
        exit()
else:
        print("Invalid input. Please enter 's' to start or 'q' to quit.")
while True:
    guess = int(input("Enter Your Guess: "))
    if guess == number:
        print("Congratulations! You guessed the correct number.")
        exit()
    else:
        print("Sorry, Guess again.")
