# Day 13 - Debugging

Notes on debugging concepts and basic error handling practiced on Day 13 of *100 Days of Code*.

## Key Takeaways

- **Tracing & Logic Bugs:** Reading code line by line to check variable state, loop conditions, and whether a function's return value is actually saved or used.
- **Common Beginner Bugs:**
  - Ignoring or not assigning the value returned by a function.
  - Loop variables that never update, causing infinite loops.
  - Mismatched variable names or variables only defined inside a branch that did not run (`NameError` / `UnboundLocalError`).
- **Handling Invalid Input (`try` / `except`):** Catching specific exceptions like `ValueError` when converting user input, and pairing it with a `while` loop so invalid entries do not crash the program.
- **Editor Warnings:** Paying attention to static analysis warnings (such as a variable potentially being undefined before use) before finishing a block.

## Quick Example

```python
while True:
    try:
        number = int(input("Type a number: "))
        break
    except ValueError:
        print("Invalid input. Type a number.")