# Calculator – Python Project

# Description

This is a basic calculator program written in Python.
It allows the user to perform addition, subtraction, multiplication, and division on two numbers.

# Features

1. Handles four basic operations: +, -, *, /

2. Checks for division by zero to avoid errors

3. Simple text-based interface

4. Beginner-friendly code

# How It Works

1. The program asks the user for:

    1. First number

    2. Operator (+, -, *, /)

    3. Second number

2. Checks which operator was entered.

3. Performs the calculation based on the operator.

4. If the operator is /, it makes sure the second number is not zero.

5. Displays the result or an error message.

# Code

```python 
a = float(input("Enter the first number: "))
c = input("Enter the operator: ")
b = float(input("Enter the second number: "))

if c == "+":
    print("Result :", a + b)
elif c == "-":
    print("Result :", a - b)
elif c == "*":
    print("Result :", a * b)
elif c == "/":
    if b != 0:
        print("Result :", a / b)
    else:
        print("Error! division by zero.")
else:
    print("Error! invalid input.")
```

# Example Output 

```
Enter the first number: 5
Enter the operator: *
Enter the second number: 4
Result : 20.0
```

# Division by Zero Example

```
Enter the first number: 8
Enter the operator: /
Enter the second number: 0
Error! division by zero.
```

# Skills Used

1. Python basics (variables, input, output)

2. Data type conversion (float)

3. Conditional statements (if, elif, else)

4. Error handling for invalid inputs