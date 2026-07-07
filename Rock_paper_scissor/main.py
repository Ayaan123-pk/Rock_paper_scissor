import random

# Possible moves
moves = ["Rock", "Paper", "Scissors"]

# Scores
player_score = 0
ai_score = 0

def ai_move():
    """Randomly choose Rock, Paper, or Scissors."""
    return random.choice(moves)

def determine_winner(player, ai):
    """Determine the winner of the round."""
    if player == ai:
        return "Tie"

    if (
        (player == "Rock" and ai == "Scissors") or
        (player == "Paper" and ai == "Rock") or
        (player == "Scissors" and ai == "Paper")
    ):
        return "Player"

    return "AI"

print("===================================")
print(" Welcome to Rock, Paper, Scissors!")
print("===================================")

while True:

    # Player input
    player = input("\nEnter Rock, Paper, or Scissors: ").capitalize()

    # Validate input
    while player not in moves:
        print("Invalid input! Please enter Rock, Paper, or Scissors.")
        player = input("Enter Rock, Paper, or Scissors: ").capitalize()

    # AI move
    computer = ai_move()

    print(f"\nYou chose: {player}")
    print(f"AI chose: {computer}")

    # Determine winner
    winner = determine_winner(player, computer)

    if winner == "Tie":
        print("It's a tie!")
    elif winner == "Player":
        print("You win this round!")
        player_score += 1
    else:
        print("AI wins this round!")
        ai_score += 1

    # Display scores
    print("\nScoreboard")
    print("-----------------")
    print(f"You: {player_score}")
    print(f"AI : {ai_score}")

    # Play again?
    play_again = input("\nPlay another round? (yes/no): ").lower()

    while play_again not in ["yes", "y", "no", "n"]:
        play_again = input("Please enter yes or no: ").lower()

    if play_again in ["no", "n"]:
        break

print("\n====================")
print(" Final Score")
print("====================")
print(f"You: {player_score}")
print(f"AI : {ai_score}")

if player_score > ai_score:
    print("Congratulations! You won the game!")
elif ai_score > player_score:
    print("The AI won the game. Better luck next time!")
else:
    print("The game ended in a tie.")

print("Thanks for playing!")