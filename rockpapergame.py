<<<<<<< HEAD
# Rock, Paper, Scissors Game

import random

Choices = ["rock", "paper", "scissors"]

print("Welcome to the Rock Paper Scissors Game!")
while True:
    user_choice = input("Enter your choice from these Rock, Paper, Scissors: ").lower()
        
    if user_choice not in Choices:
        print("Invalid Input, Enter a Valid Input.")
    else:
        print(f"You choose: {user_choice}")

        break

computer_choice = random.choice(Choices)

print(f"Computer choose: {computer_choice}")
if user_choice == computer_choice:
    print("It's a Tie!")

elif (user_choice == "rock" and computer_choice == "scissors") or \
        (user_choice == "paper" and computer_choice == "rock") or\
        (user_choice == "scissors" and computer_choice == "paper"):
    print("You Win! 🎉")

else:
    print("computer wins! 😢")
=======
# Rock, Paper, Scissors Game

import random

Choices = ["rock", "paper", "scissors"]

print("Welcome to the Rock Paper Scissors Game!")
while True:
    user_choice = input("Enter your choice from these Rock, Paper, Scissors: ").lower()
        
    if user_choice not in Choices:
        print("Invalid Input, Enter a Valid Input.")
    else:
        print(f"You choose: {user_choice}")

        break

computer_choice = random.choice(Choices)

print(f"Computer choose: {computer_choice}")
if user_choice == computer_choice:
    print("It's a Tie!")

elif (user_choice == "rock" and computer_choice == "scissors") or \
        (user_choice == "paper" and computer_choice == "rock") or\
        (user_choice == "scissors" and computer_choice == "paper"):
    print("You Win! 🎉")

else:
    print("computer wins! 😢")
>>>>>>> origin/master
