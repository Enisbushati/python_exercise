from forum_function import register_user, login_user, delete_user, sort_users


def main():
    users = {}

    while True:
        print("\n--- Forum Menu ---")
        print("1. Register User")
        print("2. Login User")
        print("3. Delete User")
        print("4. Sort Users")
        print("5. Exit")
        choice = input("Please select an option (1-6): ")

        if choice == '1':
            users = register_user(users)
        elif choice == '2':
            login_user(users)
        elif choice == '3':
            users = delete_user(users)
        elif choice == '4':
            sort_users(users)
        elif choice == '5':
            print("Exiting the forum. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
