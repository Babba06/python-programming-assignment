# rock_paper_scissors.py - Client 26
import random

def run_match():
    print("🔔🔔🔔🔔🔔")
    print("Interactive Rock, Paper, Scissors Terminal Application")
    print("🔔🔔🔔🔔🔔")
    
    valid_moves = ["rock", "paper", "scissors"]
    
    while True:
        current_move = input("Enter rock, paper, or scissors (or enter 'exit' to quit): ").strip().lower()
        
        if current_move == 'exit':
            print("Closing application framework. Goodbye!")
            break
            
        if current_move not in valid_moves:
            print("Input code unknown. Please verify word construction and try again.\n")
            continue
            
        # Select computer element randomly
        ai_move = random.choice(valid_moves)
        print("Your Move: " + current_move)
        print("Computer Move: " + ai_move)
        
        # Determine score outcomes via conditional logic rules
        if current_move == ai_move:
            print("Outcome: The round ended in a gridlock tie!")
        elif (current_move == "rock" and ai_move == "scissors") or \
             (current_move == "scissors" and ai_move == "paper") or \
             (current_move == "paper" and ai_move == "rock"):
            print("Outcome: Victory! You won this specific round.")
        else:
            print("Outcome: Defeat. The computer won this round.")
        print("🔔🔔🔔🔔🔔\n")

if __name__ == '__main__':
    run_match()
