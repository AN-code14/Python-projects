import json
import os



def save_user():
    print("====== User Registration ======")

    name = str(input("Enter your Name: \n")).strip()
    standard = input("Enter your current standard of school or college: \n").strip()
    email = input("Enter your E-mail: \n").strip()

    try:
        age = int(input("Enter your Age: \n"))
        phone = input("Enter your phone number: \n")
    except ValueError:
        print("Enter valid age and number")
        

    if name == "" or standard == "" or email == "" :
        print("All information are required")
        return

    user = {
        "Name": name,
        "Age": age,
        "standard": standard,
        "phone": phone,
        "E-mail": email,
    }

    filename = "users.json"

    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = {"users": []}
    else:
        data = {"users": []}

    data["users"].append(user)
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Your details have been saved successfully.")

save_user()