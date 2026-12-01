# Day 12 - Number Guessing Game

Console-based number guessing game built in Python as part of the **100 Days of Code** bootcamp.

## Overview

In this project, the player chooses a difficulty level (`easy` or `hard`) and tries to guess a secret number randomly picked between `1` and `100` within a limited number of attempts:
- **Easy mode:** 10 attempts (`EASY_LEVEL_TURNS`).
- **Hard mode:** 5 attempts (`HARD_LEVEL_TURNS`).
- After each guess, the program gives feedback (`Too high!` or `Too low!`) and updates remaining attempts.
- Once the round ends (win or out of attempts), the player can choose whether to play again (`y`) or exit (`n`).

## Development Notes

Unlike exercises with a guided step-by-step or `TODO`-driven structure, this project was started from a blank file, building the structure, loops, and game flow incrementally from scratch. This initial commit captures the first working version, with further refinements planned in upcoming commits.

## Concepts & Technical Features Applied

- **Constants & Configuration:** Defining global turn constants (`EASY_LEVEL_TURNS`, `HARD_LEVEL_TURNS`) for difficulty settings.
- **Functions & Return Values:** Structuring reusable logic with `set_difficulty()` and `check_answer(guess, answer, turns)`.
- **Loops & Control Flow:**
  - `while` loops for overall game sessions (`while not game_over`), active guessing rounds (`while keep_guessing`), input validation (`set_difficulty()`), and replay prompts.
  - Conditional statements (`if / elif / else`) and `break` statements to manage win/loss states and flow transitions.
- **Standard Library (`random`):** Generating the target number with `random.randint(1, 100)`.
- **String Methods & Console I/O:** Reading user input with `input()`, converting text with `.lower()`, casting guesses with `int()`, and displaying status updates via f-strings.

## Project Structure

```text
day-12-number-guessing-game/
├── main.py      # Initial playable game implementation
└── README.md    # Project documentation