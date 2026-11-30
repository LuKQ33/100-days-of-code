import random


EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5


def check_answer(guess, answer, turns):
    if guess == answer:
        return "You've got it!"
    if guess > answer:
        turns -= 1
        print("Too high!")
        return turns
    if guess < answer:
        turns -= 1
        print("Too low!")
        return turns
    return "You lose!"


def set_difficulty():
    while True:
        level = input("Choose a difficulty. Type 'easy' or 'hard': \n").lower()
        if level == 'easy':
            return EASY_LEVEL_TURNS
        if level == 'hard':
            return HARD_LEVEL_TURNS
        print("Invalid choice. Please type 'easy' or 'hard'")


game_over = False

while not game_over:
    secret_number = random.randint(1, 100)
    print("Welcome to the NumberGuesser!\n" 
          "Try to guess the randon number between 1 and 100\n")
    print(f"(Secret number is: {secret_number})")
    lives = set_difficulty()
    print(f"You have {lives} attempts")
    keep_guessing = True
    while keep_guessing:
        user_guess = int(input("Type your guess: "))
        lives = check_answer(user_guess, secret_number, lives)
        print(f"{lives} attempts left")
        if lives == 0:
            print("You lose")
            keep_guessing = False
        elif user_guess == secret_number:
            print("You win")
            keep_guessing = False
    while True:
        continue_playing = input("Do you want to play again? 'y' or 'n': ")
        if continue_playing == 'y':
            break
        elif continue_playing == 'n':
            game_over = True
            break