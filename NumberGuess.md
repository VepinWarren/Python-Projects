# Number Guess Game – Python Project

# Description

This is a simple number guessing game where the computer picks a random number between 1 and 100, and the user tries to guess it.

# Features

1. Random number generation between 1 and 100

2. Gives hints if the guess is too high or too low

3. Allows quitting anytime by pressing Q

4. Handles invalid input without crashing

# How It Works

1. Imports the random module.

2. Uses random.randint(1, 100) to pick a number for the computer.

3. Runs a loop until the user either guesses the number or quits.

4. Checks if the guess is:

    1. Higher than the number → prints Too high

    2. Lower than the number → prints Too low

    3. Equal to the number → prints Correct and ends

5. If the input is "Q" (or "q"), the game stops.

6. If the input is not a number, shows an error message.

# Code

```py
import random

comp = random.randint(1, 100)

while True:
    user = input("Enter a number between 1 to 100 or to quit press (Q): ")

    if user.upper() == "Q":
        break

    if not user.isdigit():
        print("Invalid input! Please enter a number.")
        continue

    user = int(user)

    if user > comp:
        print("Too high.")
    elif user < comp:
        print("Too low.")
    else:
        print("You got it. Correct!")
        break

print("-----Game Over-----")
```

# Example Output

```
Enter a number between 1 to 100 or to quit press (Q): 50
Too high.
Enter a number between 1 to 100 or to quit press (Q): 25
Too low.
Enter a number between 1 to 100 or to quit press (Q): 37
You got it. Correct!
-----Game Over-----
```

# Skills Used

1. Python basics (loops, conditionals, input/output)

2. Random number generation with random.randint()

3. Input validation with .isdigit() and .upper()

4. Game logic design