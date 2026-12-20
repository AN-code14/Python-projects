<<<<<<< HEAD
import random 
def number_guessing_game():
    print("Welcome to the Number Guessing Game")
    print("I'm thinking of a number between 1 and 100")

    Number = random.randint(1, 100)
    Attempts = 0

    while True:
        guess = input("Make a Guess: ")

        try: 
            guess = int(guess)
        except ValueError:
            print("Please enter a Valid Number")
            continue

        Attempts += 1
    
        if guess < Number:
            print("Too Low, Guess higher")
        elif guess > Number:
            print("Too High, Guess Lower")
        else:
            print(f"🎉 Congratulations! You've guessed the number {Number} in {Attempts} attempts.")
            break
        
        # restarting the Gmae 

    Play_again = input("Do you want to play agian (yes/no): ").lower()
    if Play_again == "yes":
        number_guessing_game()
    else:
        print("Thank you for playing! Goodbye 👋 .")

=======
import random 
def number_guessing_game():
    print("Welcome to the Number Guessing Game")
    print("I'm thinking of a number between 1 and 100")

    Number = random.randint(1, 100)
    Attempts = 0

    while True:
        guess = input("Make a Guess: ")

        try: 
            guess = int(guess)
        except ValueError:
            print("Please enter a Valid Number")
            continue

        Attempts += 1
    
        if guess < Number:
            print("Too Low, Guess higher")
        elif guess > Number:
            print("Too High, Guess Lower")
        else:
            print(f"🎉 Congratulations! You've guessed the number {Number} in {Attempts} attempts.")
            break
        
        # restarting the Gmae 

    Play_again = input("Do you want to play agian (yes/no): ").lower()
    if Play_again == "yes":
        number_guessing_game()
    else:
        print("Thank you for playing! Goodbye 👋 .")

>>>>>>> origin/master
number_guessing_game()