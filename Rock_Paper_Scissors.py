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