import random


def computer_choice():
   return random.choice(["rock","papper","scissors"])
    
def winner(user,computer):
    
    if user == computer:
        return "draw"
        
    elif (user == "rock" and computer == "scissors") or \
         (user == "papper" and computer == "rock") or \
         (user == "scissors" and computer == "papper"):
            return"You win!!!"
    
    else:
        return "Computer Win!"
        
def game():
    
    print("Welcome to rock-papper-scissors game!")
    
    while True:
        
        user = input("Enter your choice or press 'q' to quit: ").lower()
        
        if user == "q":
            print("Game end. See you.")
            break
        
        if user not in ["rock", "papper", "scissors"]:
            print("Invalid command")
            continue
            
        computer = computer_choice()
        print(f"Computer choice: {computer}")
        
        
        result = winner(user,computer)
        print(result)
        
game()