import random
choices = ["stone", "paper", "scissors"]
def computer_choice():
    return random.choice(choices)

def winner(player, computer):
    if player == computer:
        return "Draw"
    elif (player == "stone" and computer == "scissors") or (player == "paper" and computer == "stone") or (player == "scissors" and computer == "paper"):
        return "Player"
    else:
        return "Computer"