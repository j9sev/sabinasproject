# Standard module for choosing a random item for the computer
import random 

# Standard module for adding a short pause for better readability
import time   

# List of valid game options
choices = ["rock", "scissors", "paper"]

# Score and round counters (simple calculations start from 0)
wins = 0
losses = 0
draws = 0
rounds = 0

print("Welcome to Rock, Paper, Scissors!")
print("Type: rock, scissors, paper, or exit to quit.\n")

# Main game loop: runs repeatedly until the user types 'exit'
while True:
    # Read input, remove extra spaces, and convert to lowercase
    user_choice = input("Your choice: ").strip().lower()

    # Stop the loop if the user wants to quit
    if user_choice == "exit":
        break

    # Basic search: loop through the list to check if user_choice exists
    is_valid = False
    for option in choices:
        if option == user_choice:
            is_valid = True
            break  # Stop searching once a match is found

    # If the input is not in the list, ask again and start the next iteration
    if not is_valid:
        print("Invalid input. Please try again.\n")
        continue

    # Small delay before showing the computer's move
    print("Computer is choosing...")
    time.sleep(0.5)

    # Pick a random choice for the computer
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # Increase the total number of played rounds by 1
    rounds += 1

    # Compare choices using conditional statements to decide the winner
    if user_choice == computer_choice:
        print("It's a draw!\n")
        draws += 1
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "scissors" and computer_choice == "paper")
        or (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win!\n")
        wins += 1
    else:
        print("Computer wins!\n")
        losses += 1

# Display final game statistics after exiting the loop
print("\n--- Game Summary ---")
print(f"Total rounds: {rounds}")
print(f"Wins: {wins} | Losses: {losses} | Draws: {draws}")

# Simple calculation of win percentage (avoid dividing by zero if 0 rounds played)
if rounds > 0:
    win_rate = (wins / rounds) * 100
    print(f"Win rate: {win_rate:.1f}%")
else:
    print("No rounds were played.")