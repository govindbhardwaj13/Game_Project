def user_choice():
    user = input("Enter your choice (stone, paper, scissors): ").lower()
    while user not in ["stone", "paper", "scissors"]:
        print("Invalid choice. Please try again.")
        user = input("Enter your choice (stone, paper, scissors): ").lower()
    return user