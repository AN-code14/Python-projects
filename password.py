import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+"

def generate_password(length):
    password = ""
    for i in range(length):
        password += random.choice(letters)
    return password



try:
    q = int(input("Enter the length: "))
    if q <= 0:
        print("Please enter a length greater than 0: ")
    else:
        Password = generate_password(q)
        print(Password)

except ValueError:
    print("Please enter a valid integer for the length.")