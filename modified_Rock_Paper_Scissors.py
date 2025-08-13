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