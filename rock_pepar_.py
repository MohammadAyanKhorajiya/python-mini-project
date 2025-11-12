# import random

# user_wins = 0
# computer_wins = 0
#   game start with zero
# option = ["Rock","Pepar","Sissors"]


# while True:
#     user_input = input("Rock/Pepar/Sissors or Q to quite:- ").lower()
#     if user_input == "q":
#         # quit()
#         break

#     if user_input not in option:
#         #  ["Rock","Pepar","Sissors"] ane aa lahi to pan chale 
#         # or variable is good practice 
#         continue

#     random_number = random.randint(0,2)
#     # 0 = rock
#     # 1 = pepar
#     # 2 = sissors
#     computer_pick = option[random_number]
#     print("computer choose: ",computer_pick)

#     if user_input == "rock" and computer_pick =="sissors":
#         print("you won !")
#         user_wins += 1
        

#     elif user_input == "pepar" and computer_pick =="rock":
#         print("you won !")
#         user_wins += 1
        

#     elif user_input == "sissors" and computer_pick =="pepar":
#         print("you won !")
#         user_wins += 1
    
#     else:
#         print("you lost !!")
#         computer_wins +=1
        

# print("you won",user_wins, "computer wins",computer_wins)
# print("\n==================")
# print("game is over")
# print("==================\n")




# import random

# user_wins = 0
# computer_wins = 0
# options = ["rock", "paper", "scissors"]

# while True:
#     user_input = input("Rock/Paper/Scissors or Q to quit: ").lower()
#     if user_input == "q":
#         break

#     if user_input not in options:
#         print("Invalid input! Please choose Rock, Paper or Scissors.")
#         continue

#     random_number = random.randint(0, 2)
#     computer_pick = options[random_number]
#     print("Computer chose:", computer_pick)

#     if user_input == "rock" and computer_pick == "scissors":
#         print("✅ You won!")
#         user_wins += 1

#     elif user_input == "paper" and computer_pick == "rock":
#         print("✅ You won!")
#         user_wins += 1

#     elif user_input == "scissors" and computer_pick == "paper":
#         print("✅ You won!")
#         user_wins += 1

#     elif user_input == computer_pick:
#         print("It's a draw!")
#     else:
#         print("❌ You lost!")
#         computer_wins += 1

# print("\n==================")
# print("Final Score → You won:", user_wins, "Computer won:", computer_wins)
# print("Game Over")
# print("==================\n")


# or alternative method 
# winning_cases = {
#     "rock": "scissors",
#     "paper": "rock",
#     "scissors": "paper"
# }

# if computer_pick == user_input:
#     print("Draw!")
# elif winning_cases[user_input] == computer_pick:
#     print("You won!")
# else:
#     print("You lost!")




# now code explanation
# Suppose user: rock, computer: scissors
# → condition 1 true → You won!

# Suppose user: paper, computer: rock
# → condition 2 true → You won!

# Suppose user: scissors, computer: paper
# → condition 3 true → You won!

# Suppose user: rock, computer: rock
# → draw case.

# Suppose user: rock, computer: paper
# → else part → "You lost!"





# now some adavanced code 
# (3 rounds ni andar je vadhare jeet se, e winner)
import random

# Score variables
user_wins = 0
computer_wins = 0
rounds = 0

# Choices
options = ["rock", "paper", "scissors"]

print("Welcome to Rock-Paper-Scissors (Best of 3) 🎮\n")

while rounds < 3:
    user_input = input(f"Round {rounds+1} - Choose Rock/Paper/Scissors: ").lower()
    
    if user_input not in options:
        print("Invalid choice! Please type Rock, Paper, or Scissors.")
        continue

    computer_pick = random.choice(options)
    print("Computer chose:", computer_pick)

    if user_input == computer_pick:
        print("It's a draw!")
    elif (user_input == "rock" and computer_pick == "scissors") or \
         (user_input == "paper" and computer_pick == "rock") or \
         (user_input == "scissors" and computer_pick == "paper"):
        print("✅ You won this round!")
        user_wins += 1
    else:
        print("❌ Computer won this round!")
        computer_wins += 1

    rounds += 1
    print(f"Current Score: You {user_wins} - {computer_wins} Computer\n")

# Final Result
print("============================")
if user_wins > computer_wins:
    print("Congratulations! You are the Winner!")
elif computer_wins > user_wins:
    print("Computer Wins the Game!")
else:
    print("It's a Tie Match!")
print("============================")


# code explanation
# while rounds < 3:
# Game 3 rounds sudhi chalavse.
# Ek-ek round pachi rounds += 1.
# computer_pick = random.choice(options)
# random.choice() list mathi direct ek element apse (0–2 random number karva ni jarur nathi).
# Cleaner code.
# Winning conditions ek sathi check karva ma aave: