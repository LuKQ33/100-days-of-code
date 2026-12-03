# TODO-1: Get two distinct random picks from data (first_pick and second_pick).

# TODO-2: Format and display both picks clearly without showing follower counts.

# TODO-3: Ask the user to guess who has more followers ('A' or 'B').

# TODO-4: Compare follower counts, check if the user guessed right, and update the score.

# TODO-5: If correct, promote B to A, pick a new distinct B, and continue the game loop.


from game_data import data

import random

import art

def get_random():
    """Return a single randomly selected entry from the game data list."""
    pick = random.randrange(len(data))
    random_pick = data[pick]
    return random_pick


def format_account(account):
    """Format an account dictionary into a readable string without follower count."""
    name = account['name']
    country = account['country']
    description = account['description']
    return f"{name}, a {description} from {country}"


def compare_accounts(account_a, account_b):
    """Compare follower counts of two accounts and return 'a' or 'b'."""
    followers_a = account_a['follower_count']
    followers_b = account_b['follower_count']
    if followers_a > followers_b:
        return 'a'
    else:
        return 'b'


# Pick initial distinct accounts for the first round
first_pick = get_random()
second_pick = get_random()
while second_pick == first_pick:
    second_pick = get_random()

score = 0

keep_guessing = True

# Main game loop: continues until the player guesses wrong
while keep_guessing:
    print(art.logo)
    print(f"\nCompare A: {format_account(first_pick)}")
    print(art.vs)
    print(f"Against B: {format_account(second_pick)}")
    # Re-prompt until the user enters a valid option ('A' or 'B')
    while True:
        user_pick = input("Who has more followers?: Pick 'A' or 'B': ").strip().lower()
        if user_pick not in ['a', 'b']:
            print("Pick 'A' or 'B'")
        else:
            break
    higher_account = compare_accounts(first_pick, second_pick)
    if user_pick == higher_account:
        score += 1
        print(f"Score: {score}", "\n" * 5)
        # Promote B to A and draw a new distinct B for the next round
        first_pick = second_pick
        second_pick = get_random()
        while second_pick == first_pick:
            second_pick = get_random()
    else:
        # End the game and display final score on a wrong guess
        print(f"Score: {score}")
        print("Game over")
        keep_guessing = False
