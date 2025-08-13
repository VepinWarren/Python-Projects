# Greet Message – Python Project

# Description

This Python program displays the current time and greets the user based on the time of the day.

# Features

1. Displays the current time in HH:MM:SS format

2. Greets the user with:

    1. Good Morning

    2. Good Afternoon

    3. Good Evening

    4. Good Night

3. Uses Python’s built-in time module

# How It Works

1. The program imports the time module.

2. Uses time.strftime() to get the current hours, minutes, and seconds.

3. Prints the current time.

4. Uses if-elif conditions to compare the hour and display the correct greeting:

    1. <= 11 → Good Morning

    2. <= 17 → Good Afternoon

    3. <= 20 → Good Evening

    4. <= 23 → Good Night

# Code

```python
import time

hours = time.strftime("%H")
minutes = time.strftime("%M")
seconds = time.strftime("%S")

print(hours, ":", minutes, ":", seconds)

if hours <= "11":
    print("Assistant : Good Morning Sir!")
elif hours <= "17":
    print("Assistant : Good Afternoon Sir!")
elif hours <= "20":
    print("Assistant : Good Evening Sir!")
elif hours <= "23":
    print("Assistant : Good Night Sir!") 
```

# Example Output 

```
14 : 35 : 22
Assistant : Good Afternoon Sir!
```

# Skills Used

1. Python basics (printing, conditional statements)

2. Time formatting with time.strftime()

3. String comparison for time values
