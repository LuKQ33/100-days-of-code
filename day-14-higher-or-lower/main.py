# TODO-1: Get two distinct random picks from data (first_pick and second_pick).

# TODO-2: Format and display both picks clearly without showing follower counts.

# TODO-3: Ask the user to guess who has more followers ('A' or 'B').

# TODO-4: Compare follower counts, check if the user guessed right, and update the score.

# TODO-5: If correct, promote B to A, pick a new distinct B, and continue the game loop.


from game_data import data
import random
print(len(data))

def get_random():
    pick = random.randrange(len(data))
    random_pick = data[pick]
    return random_pick


first_pick = get_random()
second_pick = get_random()
while second_pick == first_pick:
    second_pick = get_random()
print(f"Compare A : {first_pick} \n"
      f"Against B: {second_pick}")

score = 0
