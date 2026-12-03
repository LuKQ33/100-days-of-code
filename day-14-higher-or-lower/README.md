# Day 14 - Higher Lower Game

Console-based Higher Lower guessing game built in Python as part of the **100 Days of Code** bootcamp.

## Overview

In this game, the player compares two entries from `game_data.py` (`Compare A` vs. `Against B`) and guesses who has more followers, building a streak (`score`) until making an incorrect choice.

## Development Notes & TODO Roadmap

Just like the previous project, this exercise started from a blank slate without course-provided `TODO` prompts or step-by-step scaffolding. I wrote the `TODO` list myself to break the problem down into manageable pieces and build the structure incrementally from scratch:

- [x] **TODO-1:** Get two distinct random picks from `data` (`first_pick` and `second_pick`).
- [ ] **TODO-2:** Format and display both picks clearly without showing follower counts.
- [ ] **TODO-3:** Ask the user to guess who has more followers (`'A'` or `'B'`).
- [ ] **TODO-4:** Compare follower counts, check if the user guessed right, and update the score.
- [ ] **TODO-5:** If correct, promote `B` to `A`, pick a new distinct `B`, and continue the game loop.

## Project Structure

```text
day-14-higher-lower/
├── game_data.py # Dataset of entries with name, follower count, description, and country
├── main.py      # Initial game structure, self-defined TODOs, and random selection logic
└── README.md    # Project progress and documentation (updated iteratively)