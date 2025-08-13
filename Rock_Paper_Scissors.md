# Rock, Paper, Scissors – Python Project

# Description 

This Python program is a simple implementation of the classic Rock, Paper, Scissors game.
The user plays against the computer, and the winner is decided based on the standard game rules.

# Features

1. Player vs Computer gameplay

2. Random computer choice

3. Shows both player and computer selections

4. Declares Win, Lose, or Draw

5. How It Works

# How It Works

1. Imports the random module.

2. Asks the user to choose: "Rock", "Paper", or "Scissors".

3. The computer randomly chooses one option using random.choice().

4. The program compares both choices using if-elif conditions:

    1. Same choice → Draw

    2. Rock beats Scissors

    3. Paper beats Rock

    4. Scissors beats Paper

5. Displays the result and ends the game.

# Code

```python 
import random 

user = input("Rock, Paper, Scissors: ")
options = ("Rock", "Paper", "Scissors")
comp = random.choice(options)

print(f"You Chose {user}")
print(f"Interpreter Chose {comp}")

if user == comp:
    print("Draw")
elif (user == "Rock" and comp == "Scissors") or \
     (user == "Paper" and comp == "Rock") or \
     (user == "Scissors" and comp == "Paper"):
    print("You Win.")
else:
    print("You Lose.")

print("-----Game Over-----")
```

# Example Output

```
Rock, Paper, Scissors: Rock
You Chose Rock
Interpreter Chose Scissors
You Win.
-----Game Over-----
```

# Skills Used

1. Python basics (input/output, conditionals)

2. Random number generation with random.choice()

3. String formatting with f-strings