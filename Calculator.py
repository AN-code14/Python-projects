<<<<<<< HEAD
First  = int(input("Enter a Number "))
Operation = input("Enter the operation you want to perform (+, -, *, /): ")
Second = int(input("Enter second Number "))

if Second == 0 and Operation == '/':
    print("Error: Division by zero is not allowed.")
    
elif Operation not in ['+' , '-' ,'*' ,'/']:
    print("Invalid operation. Please enter one of +, -, *, /.")

else:
    print(f"The result of {First} {Operation} {Second} is: {eval(f'{First} {Operation} {Second}')}")
=======
First  = int(input("Enter a Number "))
Operation = input("Enter the operation you want to perform (+, -, *, /): ")
Second = int(input("Enter second Number "))

if Second == 0 and Operation == '/':
    print("Error: Division by zero is not allowed.")
    
elif Operation not in ['+' , '-' ,'*' ,'/']:
    print("Invalid operation. Please enter one of +, -, *, /.")

else:
    print(f"The result of {First} {Operation} {Second} is: {eval(f'{First} {Operation} {Second}')}")
>>>>>>> origin/master
