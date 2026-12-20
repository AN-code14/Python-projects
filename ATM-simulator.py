<<<<<<< HEAD
import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*_+=-"

print("_*_*_*_*_*_ ATM Simulator _*_*_*_*_*_")


balance = float(0)

def password_generator(length):
    password = ""
    for i in range(length):
        password += random.choice(letters)
    return password


def main():
    print("\n1.Check balance")
    print("2.Deposite Money")
    print("3.Withdraw Money")
    print("4.Exit the ATM Simulator")

def check_balance():
    global balance
    print(f"₹{balance} is your current balance.")

def deposit_money():
    global balance
    try:

        deposit = int(input(f"Enter amount of money, you have to deposit ₹"))

        if deposit > 0 :
            balance += deposit
            print(f"₹{deposit} has been deposited to your account.")
            print(f"Your current account balance is ₹{balance}.")
        else:
            print("Enter amount greater than Zero(0)")

    except ValueError:
        print("Enter Valid Amount.")

def withdraw_money():
    global balance
    try:
        withdraw = float(input(f"Enter amount of money, you want to withdraw:₹"))

        if withdraw > balance :
            print("Insufficiant balance")

        elif withdraw <= 0 :
            print("Enter Valid amount")

        else:
            balance -= withdraw
            print(f"₹{withdraw} has been debited from your account.")
            print(f"remaining Balance ₹ {balance}")

    except ValueError:
        print("Enter a Valid Term.")

try:
    name = input("Enter your name: ")
    print(f"Hello {name}!, Welcome to the ATM Simulator")
    l = input("Before you access your account let's get your ATM Password for more security, enter the length of the password you want to create for your ATM: ")
    try:

        if l <= 0:
            print("Enter a valid length")
        else:
            Password= password_generator(l)
            print(Password)

    except ValueError:
        print("Enter a Valid length")

    while True:
        main()
        try:
            choice = int(input("Enter the Task number to perform that Task: "))

            if choice == 1:
                check_balance()

            elif choice == 2:
                deposit_money()

            elif choice == 3:
                withdraw_money()

            elif choice == 4:
                print("Thanks for Playing ATM simulator.")
                break

            else:
                print("Please Enter a Number between 1 to 4")
            
        except ValueError:
            print("Enter a Valid Number")
        
except Exception as e:
=======
import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*_+=-"

print("_*_*_*_*_*_ ATM Simulator _*_*_*_*_*_")


balance = float(0)

def password_generator(length):
    password = ""
    for i in range(length):
        password += random.choice(letters)
    return password


def main():
    print("\n1.Check balance")
    print("2.Deposite Money")
    print("3.Withdraw Money")
    print("4.Exit the ATM Simulator")

def check_balance():
    global balance
    print(f"₹{balance} is your current balance.")

def deposit_money():
    global balance
    try:

        deposit = int(input(f"Enter amount of money, you have to deposit ₹"))

        if deposit > 0 :
            balance += deposit
            print(f"₹{deposit} has been deposited to your account.")
            print(f"Your current account balance is ₹{balance}.")
        else:
            print("Enter amount greater than Zero(0)")

    except ValueError:
        print("Enter Valid Amount.")

def withdraw_money():
    global balance
    try:
        withdraw = float(input(f"Enter amount of money, you want to withdraw:₹"))

        if withdraw > balance :
            print("Insufficiant balance")

        elif withdraw <= 0 :
            print("Enter Valid amount")

        else:
            balance -= withdraw
            print(f"₹{withdraw} has been debited from your account.")
            print(f"remaining Balance ₹ {balance}")

    except ValueError:
        print("Enter a Valid Term.")

try:
    name = input("Enter your name: ")
    print(f"Hello {name}!, Welcome to the ATM Simulator")
    l = input("Before you access your account let's get your ATM Password for more security, enter the length of the password you want to create for your ATM: ")
    try:

        if l <= 0:
            print("Enter a valid length")
        else:
            Password= password_generator(l)
            print(Password)

    except ValueError:
        print("Enter a Valid length")

    while True:
        main()
        try:
            choice = int(input("Enter the Task number to perform that Task: "))

            if choice == 1:
                check_balance()

            elif choice == 2:
                deposit_money()

            elif choice == 3:
                withdraw_money()

            elif choice == 4:
                print("Thanks for Playing ATM simulator.")
                break

            else:
                print("Please Enter a Number between 1 to 4")
            
        except ValueError:
            print("Enter a Valid Number")
        
except Exception as e:
>>>>>>> origin/master
    print("Something went wrong, e")