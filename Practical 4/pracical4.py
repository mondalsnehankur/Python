# --------------------------------------------------
# 1. Write a program that asks the user to enter their age. Use exception handling to ensure that the user enters a valid integer and handle cases where non-integer inputs are provided.
# --------------------------------------------------

try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)

except ValueError:
    print("Invalid input! Please enter a valid integer.")


# --------------------------------------------------
# 2. Create a list of integers. Ask the user for an index and display the corresponding element from the list. Handle the case where the index is out of bounds.
# --------------------------------------------------

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter an index: "))
    print("Element at index", index, "is:", numbers[index])

except ValueError:
    print("Invalid input! Please enter an integer index.")

except IndexError:
    print("Error! Index is out of bounds.")


# --------------------------------------------------
# 3. Write a program that simulates a login system. Ask the user for a username and password. If the password is less than 8 characters, raise a custom exception WeakPasswordException.
# Give me the codes in python
# --------------------------------------------------

class WeakPasswordException(Exception):
    pass


try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if len(password) < 8:
        raise WeakPasswordException(
            "Password must contain at least 8 characters!"
        )

    print("Login successful!")
    print("Welcome,", username)

except WeakPasswordException as e:
    print("Login Error:", e)

