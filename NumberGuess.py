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