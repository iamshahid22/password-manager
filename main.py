import random
import string
import os

FILE_NAME = "passwords.txt"



# PASSWORD GENERATOR
# ----------------------------

def generate_password(length):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password



# PASSWORD STRENGTH CHECKER
# ----------------------------

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score == 3:
        return "Medium"

    else:
        return "Strong"



# SAVE PASSWORD
# ----------------------------

def save_password(website, username, password):

    if not os.path.exists(FILE_NAME):
        open(FILE_NAME, "w").close()

    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split(",")

            if len(data) >= 1 and data[0].lower() == website.lower():
                print("Website already exists!")
                return

    with open(FILE_NAME, "a") as file:
        file.write(f"{website},{username},{password}\n")

    print("Password saved successfully!")



# VIEW PASSWORDS
# ----------------------------

def view_passwords():

    if not os.path.exists(FILE_NAME):
        print("No passwords found!")
        return

    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

    if not lines:
        print("No passwords stored!")
        return

    print("\n----- SAVED PASSWORDS -----")

    for line in lines:
        website, username, password = line.strip().split(",")
        print(f"Website : {website}")
        print(f"Username: {username}")
        print(f"Password: {password}")
        print("-" * 30)

    print(f"Total Passwords: {len(lines)}")



# SEARCH PASSWORD
# ----------------------------

def search_password():

    website = input("Enter website name: ")

    if not os.path.exists(FILE_NAME):
        print("No passwords found!")
        return

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            data = line.strip().split(",")

            if data[0].lower() == website.lower():
                print("\nPassword Found")
                print(f"Website : {data[0]}")
                print(f"Username: {data[1]}")
                print(f"Password: {data[2]}")
                found = True
                break

    if not found:
        print("Website not found!")



# DELETE PASSWORD
# ----------------------------

def delete_password():

    website = input("Enter website to delete: ")

    if not os.path.exists(FILE_NAME):
        print("No passwords found!")
        return

    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

    deleted = False

    with open(FILE_NAME, "w") as file:
        for line in lines:
            data = line.strip().split(",")

            if data[0].lower() != website.lower():
                file.write(line)
            else:
                deleted = True

    if deleted:
        print("Password deleted successfully!")
    else:
        print("Website not found!")



# MAIN PROGRAM
# ----------------------------

while True:

    print(" PASSWORD GENERATOR & MANAGER ")
    print("==============================")
    print("1. Generate Password")
    print("2. Save Password")
    print("3. View Passwords")
    print("4. Search Password")
    print("5. Delete Password")
    print("6. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":

        try:
            length = int(input("Password Length: "))

            password = generate_password(length)

            print("\nGenerated Password:", password)
            print("Strength:", check_strength(password))

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":

        website = input("Website Name: ")
        username = input("Username/Email: ")

        choice2 = input(
            "Generate Password Automatically? (y/n): "
        )

        if choice2.lower() == "y":

            length = int(input("Password Length: "))

            password = generate_password(length)

            print("Generated Password:", password)

        else:
            password = input("Enter Password: ")

        save_password(
            website,
            username,
            password
        )

    elif choice == "3":
        view_passwords()

    elif choice == "4":
        search_password()

    elif choice == "5":
        delete_password()

    elif choice == "6":

        print("Thank you for using Password Manager!")
        break

    else:
        print("Invalid Choice!")