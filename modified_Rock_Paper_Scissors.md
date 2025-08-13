# Rock, Paper, Scissors – Loop Version

# Description

This Python program lets the user play Rock, Paper, Scissors against the computer multiple times in a loop.
The user can quit anytime by pressing Q.

# Features

1. Continuous gameplay until the player quits

2. Random computer choices

3. Shows both player and computer choices

4. Declares Win, Lose, or Draw

5. Handles invalid inputs

# How It Works

1. Imports the random module.

2. Stores the three valid choices (Rock, Paper, Scissors) in a tuple.

3. Loops forever until the user types "Q".

4. Each round:

    1. The computer picks a random choice.

    2. The user enters their choice.

    3. The program compares and decides the result.

5. Displays the result and continues until the user quits.

# Code 

```python 
import random

options = ("Rock", "Paper", "Scissors")

while True:
    comp = random.choice(options)
    user = input("Rock, Paper, Scissors or to quit press (Q): ")

    if user == "Q":
        break

    print(f"You Chose {user}")
    print(f"Interpreter Chose {comp}")

    if user == comp:
        print("Draw")
    elif (user == "Rock" and comp == "Scissors") or \
         (user == "Paper" and comp == "Rock") or \
         (user == "Scissors" and comp == "Paper"):
        print("You Win.")
    elif user in options:
        print("You Lose.")
    else:
        print("Invalid Choice! Please enter Rock, Paper, or Scissors.")

print("-----Game Over-----")
```

# Example Output

```
Rock, Paper, Scissors or to quit press (Q): Rock
You Chose Rock
Interpreter Chose Scissors
You Win.
Rock, Paper, Scissors or to quit press (Q): Paper
You Chose Paper
Interpreter Chose Scissors
You Lose.
Rock, Paper, Scissors or to quit press (Q): Q
-----Game Over-----
```

# Skills Used

1. Python basics (input/output, loops, conditionals)

2. Random number generation with random.choice()

3. String formatting with f-strings

4. Input validation