#Password Strength Validator
password = input("Enter Password: ")

has_uppercase = any(char.isupper() for char in password)

has_digit = any(char.isdigit() for char in password)

if (len(password) >= 8 and
    has_uppercase and
    has_digit and
    password != "password123"):

    print("Password Status: Valid")

else:

    print("Password Status: Invalid")
