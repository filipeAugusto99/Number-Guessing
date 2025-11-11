import random
from art import logo


def difficulty(chosen_difficulty):
    
    # between this numbers chose one
    chosen_number = random.choice(list_of_numbers())

    while chosen_difficulty > 0:
        guess = int(input(f"You have {chosen_difficulty} attempts remaining to guess the number.\n"
                          f"Make a guess: "))
        if guess == chosen_number:
            print(f"You got it! The answer was {chosen_number}.")
            break
        if guess < chosen_number:
            print("Too low.\n"
                  "Guess again.")
            chosen_difficulty -= 1
        if guess > chosen_number:
            print("Too high. \n"
                  "Guess again")
            chosen_difficulty -= 1

        if chosen_difficulty == 0:
            print("You've run out of guesses. Refresh the page to run again")
            break


def list_of_numbers():
    # receives numbers from 1 to 100
    list_numbers = []

    for number in range(1, 101):
        list_numbers.append(number)

    return list_numbers


def play():

    print(logo)



    # difficulty
    easy = 10
    hard = 5
    game_over = False


    while not game_over:

        player_choice = input("Welcome to the Number Guessing Game!\n"
                            "I'm thinking of a number between 1 and 100.\n"
                            "Choose a difficulty. Type 'easy' or 'hard':")

        if player_choice == "easy":
            difficulty(easy)
            game_over = True

        elif player_choice == "hard":
            difficulty(hard)
            game_over = True
        else:
            print("Error, digit only 'easy' or 'hard'!")


play()