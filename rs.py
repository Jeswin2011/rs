import random

choices=["rock","paper","scissors"]

user=input("Enter rock, paper, or scissors: ").lower()
ai=random.choice(choices)

print("AI chose:",ai)

if user==ai:
    print("Draw")
elif (user=="rock" and ai=="scissors") or (user=="paper" and ai=="rock") or (user=="scissors" and ai=="paper"):
    print("You win")
else:
    print("AI wins")
