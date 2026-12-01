import random
import art

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

def check_answer(guess, answer, turns):
    """Compare guess against answer, print feedback, and return remaining turns."""
    if guess == answer:
        print("You've got it!")
        return turns
    elif guess > answer:
        turns -= 1
        print("Too high!")
        return turns
    else:
        turns -= 1
        print("Too low!")
        return turns


def set_difficulty():
    """Prompt until a valid difficulty is chosen and return its starting turns."""
    # Loop until a valid option triggers an early return
    while True:
        level = input("Choose a difficulty. Type 'easy' or 'hard': \n").lower().strip()
        if level == 'easy':
            return EASY_LEVEL_TURNS
        elif level == 'hard':
            return HARD_LEVEL_TURNS
        print("Invalid choice. Please type 'easy' or 'hard'")


game_over = False

while not game_over:
    secret_number = random.randint(1, 100)
    print(f"\n{art.logo}")
    print("\n\nWelcome to the NumberGuesser!\n" 
          "Try to guess the random number between 1 and 100\n")
    # print(f"(Secret number is: {secret_number})") # Kept commented for quick debugging; remove before production
    lives = set_difficulty()
    print(f"You have {lives} attempts")
    keep_guessing = True
    while keep_guessing:
        while True:
            user_guess = input("Type your guess: ")
            if user_guess.isdigit():
                user_guess = int(user_guess)
                break
            else:
                print("Invalid input. Type a number")
                continue

        lives = check_answer(user_guess, secret_number, lives)
        print(f"{lives} attempts left")
        if lives == 0:
            print("You lose")
            keep_guessing = False
        elif user_guess == secret_number:
            print("You win")
            keep_guessing = False
    while True:
        continue_playing = input("\n\nDo you want to play again? 'y' or 'n': ").strip().lower()
        if continue_playing == 'y':
            break
        elif continue_playing == 'n':
            game_over = True
            print("\n\nSee you next time!")
            break