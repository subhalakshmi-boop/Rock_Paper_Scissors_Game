import random
print("Rock Paper Scissors - Player1 vs player2")
choices = ["rock", "paper", "scissors"]
while True:
    player1 = input("Enter rock / paper / scissors: ").lower()
    if player1 not in choices:
        print("Invalid input! Try again.\n")
        continue
    player2 = random.choice(choices)
    print("Opponent chose:", player2)
    if player1 == player2:
        print("It's a Tie!")
    elif (player1 == "rock" and player2 == "scissors") or \
         (player1 == "paper" and player2 == "rock") or \
         (player1 == "scissors" and player2 == "paper"):
        print("You Win!")
    else:
        print("Opponent Wins!")
    again = input("Play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing")
        break
