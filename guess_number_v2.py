import random

play = True

while play:
    lowest_num = 1
    highest_num = 100
    answer = random.randint(lowest_num, highest_num)
    guesses = 0

    print("Phyton Number Guessing Game")

    while True:

        guess = input(f"Select a number between {lowest_num} and {highest_num}: ")

        if not guess.isdigit(): #rakam değilse
            print("Invalid guess")
            print(f"Please select a number between {lowest_num} and {highest_num}")
            continue

        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print("That number is out of range")
        elif guess < answer - 10:
            print("Too low")
        elif guess > answer + 10:
            print("Too high")
        elif guess < answer:
            print("Getting warm but still low")
        elif guess > answer:
            print("Getting warm but still high")
        else:
            print(f"CORRECT! You guessed it in {guesses} tries")
            break

    again = input("Do you want to play again, type yes or no ").lower()
    if again == "no":
        play = False


print("Game over")
