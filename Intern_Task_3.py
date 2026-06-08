import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


print("===================================")
print("     RANDOM PASSWORD GENERATOR     ")
print("===================================")

while True:
    try:
        password_length = int(input("\nEnter password length: "))

        if password_length < 4:
            print("Password length should be at least 4 characters.")
            continue

        password = generate_password(password_length)

        print("\nGenerated Password:", password)

        choice = input("\nGenerate another password? (Y/N): ").lower()

        if choice != "y":
            print("\nThank you for using the Password Generator!")
            break

    except ValueError:
        print("Please enter a valid numeric value.")
