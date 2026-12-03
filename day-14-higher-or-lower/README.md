# Day 14 - Higher Lower Game

Console-based Higher Lower guessing game built in Python as part of the **100 Days of Code** bootcamp.

## Overview

In this game, the player compares two entries from `game_data.py` (`Compare A` vs. `Against B`) and guesses who has more followers, building a streak (`score`) until making an incorrect choice.

Version `1.0` is complete and playable in the console, including input validation for `'A'` or `'B'`, score tracking, promoting `B` to `A` on correct guesses, displaying the score and `"Game over"` on a wrong guess, and ASCII art (`art.logo` and `art.vs`).

## Development Notes & TODO Roadmap

Just like the previous project, this exercise started from a blank slate without course-provided `TODO` prompts or step-by-step scaffolding. I wrote the `TODO` list myself to break the problem down into manageable pieces and build the structure incrementally from scratch:

- [x] **TODO-1:** Get two distinct random picks from `data` (`first_pick` and `second_pick`).
- [x] **TODO-2:** Format and display both picks clearly without showing follower counts.
- [x] **TODO-3:** Ask the user to guess who has more followers (`'A'` or `'B'`).
- [x] **TODO-4:** Compare follower counts, check if the user guessed right, and update the score.
- [x] **TODO-5:** If correct, promote `B` to `A`, pick a new distinct `B`, and continue the game loop.

## Current Progress & Dataset

- Replaced the initial dataset with a custom `game_data.py` containing 70 entries split 50/50 between Argentina (35) and international figures/clubs/creators (35), with unique `follower_count` values.
- Added `format_account()` to display each option's name, description, and country without revealing follower counts, alongside the duplicate guard for `first_pick` and `second_pick`.

## Concepts Applied

- **Functions & Docstrings:** Modular helpers (`get_random()`, `format_account()`, `compare_accounts()`) documented with docstrings.
- **Lists & Dictionaries:** Selecting entries from a 70-item dataset (35 Argentinian and 35 international) with unique `float` follower counts to prevent ties.
- **Loops & Conditionals:** `while` loops for non-duplicate picks, input validation, and the main `keep_guessing` game loop, paired with `if / else` score and game-over logic.
- **Modules & String Formatting:** Using `random`, `art`, and `game_data`, plus f-strings and `.strip().lower()` input normalization.
- 
## Project Structure

```text
day-14-higher-lower/
├── art.py       # ASCII logo and VS banner
├── game_data.py # 70-entry dataset (35 Argentina / 35 international) with unique float follower counts
├── main.py      # v1.0 game logic, functions, input validation, and round loop
└── README.md    # Project documentation and progress