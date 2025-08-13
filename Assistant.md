# Assistant – Python Project

# Description

This Python project is a simple web assistant that can open popular websites like Google, YouTube, and Chess.com based on the user’s choice.

# Features

1. Menu-driven interface

2. Opens websites directly in the default browser

3. Uses Python’s built-in webbrowser module

4. Simple and beginner-friendly code

# How It Works

1. The program imports the webbrowser module.

2. Displays a menu with three website options.

3. Takes user input (1, 2, or 3).

4. Based on the input, opens the corresponding website.

5. Prints a goodbye message.

# Code

```python
import webbrowser
print("1. Open Google")
print("2. Open Youtube")
print("3. Open Chess")
user = input("Assistant : Enter Your Choice (1,2,3) : ")
if user == "1":
    webbrowser.open("www.google.com")
elif user == "2":
    webbrowser.open("www.youtube.com")
elif user == "3":
    webbrowser.open("www.chess.com")
print("Assistant : Thank You, Bye.")
```

# Example Output

```
1. Open Google
2. Open Youtube
3. Open Chess
Assistant : Enter Your Choice (1,2,3) : 2
Assistant : Thank You, Bye.
```
(This would open YouTube in your default browser)

# Skills Used

1. Python basics (printing, input, conditions)

2. webbrowser module

3. Control flow with if / elif