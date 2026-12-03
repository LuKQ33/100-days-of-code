# Day 14 - Higher Lower Game

Console-based Higher Lower guessing game built in Python as part of the **100 Days of Code** bootcamp.

## Overview

In this game, the player compares two entries from `game_data.py` (`Compare A` vs. `Against B`) and guesses who has more followers, building a streak (`score`) until making an incorrect choice.

## Development Notes & TODO Roadmap

Just like the previous project, this exercise started from a blank slate without course-provided `TODO` prompts or step-by-step scaffolding. I wrote the `TODO` list myself to break the problem down into manageable pieces and build the structure incrementally from scratch:

- [x] **TODO-1:** Get two distinct random picks from `data` (`first_pick` and `second_pick`).
- [x] **TODO-2:** Format and display both picks clearly without showing follower counts.
- [ ] **TODO-3:** Ask the user to guess who has more followers (`'A'` or `'B'`).
- [ ] **TODO-4:** Compare follower counts, check if the user guessed right, and update the score.
- [ ] **TODO-5:** If correct, promote `B` to `A`, pick a new distinct `B`, and continue the game loop.

## Current Progress & Dataset

- Replaced the initial dataset with a custom `game_data.py` containing 70 entries split 50/50 between Argentina (35) and international figures/clubs/creators (35), with unique `follower_count` values.
- Added `format_account()` to display each option's name, description, and country without revealing follower counts, alongside the duplicate guard for `first_pick` and `second_pick`.

## Project Structure

```text
day-14-higher-lower/
├── game_data.py # Custom dataset: 70 entries (50% Argentina, 50% international)
├── main.py      # Game logic in progress (TODO-1 and TODO-2 completed)
└── README.md    # Project progress and documentation (updated iteratively)