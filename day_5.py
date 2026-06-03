import random

def play_game():
    number = random.randint(1, 100)
    guesses = 0

    while True:
        guess = int(input("Guess a number between 1 and 100: "))
        guesses += 1

        if guess < number:
            print("Too low")
        elif guess > number:
            print("Too high")
        else:
            print("Congratulations! You guessed the number.")
            print(f"You got it in {guesses} guesses!")
            break

play_game()