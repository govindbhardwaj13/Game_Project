from logic import computer_choice, winner
from menu import show_menu
from player import user_choice
from score import update_score, display_score, reset_score
def game():
    user = user_choice()
    computer = computer_choice()
    print(f"\nYou chose: {user}")
    print(f"Computer chose: {computer}")
    result = winner(user, computer)
    if result == "Draw":
        print("It's a tie!")
    elif result == "Player":
        print("You win!")
    else:
        print("Computer wins!")
    update_score(result)


while True:
    show_menu()
    choice = input("Enter your choice: ")
    if choice == "1":
        game()
    elif choice == "2":
        display_score()
    elif choice == "3":
        reset_score()
    elif choice == "4":
        print("Exiting the game. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")