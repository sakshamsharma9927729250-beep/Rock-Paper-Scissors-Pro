import random

print("welcome to rock , paper , scissor game!!!")
print("-------------------------------------------")
print("type your choice: ROCK , PAPER , SCISSOR")
print("-------------------------------------------")
print("Type 'EXIT' to quit the game")
print("------------------------------------------")
print("let's see can you defeat the AI or NOT")

choices = ["ROCK", "PAPER", "SCISSOR"]

while True:
    human = input("human :").upper()

    if human == "EXIT":
        print("Goodbye!")
        break

    if human not in choices:
        print("Invalid choice. Please choose ROCK, PAPER, or SCISSOR.")
        continue

    ai = random.choice(choices)
    print(f"AI : {ai}")

    if human == ai:
        print("It's a tie!")
    elif (human == "ROCK" and ai == "SCISSOR") or (human == "PAPER" and ai == "ROCK") or (human == "SCISSOR" and ai == "PAPER"):
        print("You win!")
    else:
        print("AI wins!")
    