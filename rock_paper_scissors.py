import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(player, computer):
    if player == computer:
        return "tie"
    wins_against = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
    if wins_against[player] == computer:
        return "player"
    return "computer"

def play_game():
    print("=" * 40)
    print("   Welcome to Rock Paper Scissors!")
    print("=" * 40)

    player_score = 0
    computer_score = 0
    rounds = 0

    while True:
        print(f"\nScore  ->  You: {player_score}  |  Computer: {computer_score}")
        print("Enter your choice: rock / paper / scissors / quit")
        player_input = input("Your choice: ").strip().lower()

        if player_input == "quit":
            print("\nThanks for playing! Final Score:")
            print(f"  You: {player_score}  |  Computer: {computer_score}")
            if player_score > computer_score:
                print("You win overall! 🎉")
            elif computer_score > player_score:
                print("Computer wins overall!")
            else:
                print("It's a draw overall!")
            break

        if player_input not in ["rock", "paper", "scissors"]:
            print("Invalid input. Please enter rock, paper, or scissors.")
            continue

        computer_input = get_computer_choice()
        print(f"Computer chose: {computer_input}")

        result = determine_winner(player_input, computer_input)
        rounds += 1

        if result == "tie":
            print("It's a TIE!")
        elif result == "player":
            print("You WIN this round! ✓")
            player_score += 1
        else:
            print("Computer WINS this round!")
            computer_score += 1

if __name__ == "__main__":
    play_game()
