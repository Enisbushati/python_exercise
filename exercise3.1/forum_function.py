def register_user(users):
    username = input("Please enter your username : ").strip()
    if username in users:
        print(" Uswername already exists. Please try again with a new username.")
        return
    password = input("Please enter your pasword : ").strip()
    users[username] = password
    print("User registered successfully.")
    return users


def login_user(users):
    username = input("Please enter your username : ").strip()
    password = input("Please enter your pasword : ").strip()
    if username in users and users[username] == password:
        print("Login successful.")
        return True
    else:
        print("Invalid username or password.")
        return False


def delete_user(users):
    username = input("Please enter your username you want to delete:")
    if username in users:
        del users[username]
        print("User deleted successfuly.")
    else:
        print("User is not found.")
    return users


def sort_users(users):
    if not users:
        print("No users to sort.")
        return
    for username in sorted(users.keys()):
        print(username)
