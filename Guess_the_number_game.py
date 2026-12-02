

import random

number_to_guess = random.randint(1,100)
number_of_guesses = 0

while True:
    try:
        guess = int(input("Enter a number (1-100): "))
        if guess > number_to_guess:
            print("Too high")
            number_of_guesses += 1
        elif guess < number_to_guess:
            print("Too low")
            number_of_guesses += 1
        else:
            print("Congrats! you guesses the number")
            break
    except ValueError:
        print("Invalid input!")

print(f"Number of guesses: {number_of_guesses}")