player_score = 0
computer_score = 0
def update_score(result):
    global player_score, computer_score
    if result == "Player":
        player_score += 1
    elif result == "Computer":
        computer_score += 1

def display_score():
    print("\n------SCOREBOARD------")
    print(f"Your score: {player_score}")
    print(f"Computer Score: {computer_score}")
    print('======================================')
def reset_score():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    print("\nScores have been reset.")