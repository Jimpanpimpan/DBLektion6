from base import my_session
from user import User

def print_menu():
    print("\n--- USER QUERY MENU ---")
    print("1. List first 10 users")
    print("2. Find user by ID")
    print("3. Search users by first name")
    print("4. Count total number of users")
    print("5. List users sorted by last name")
    print("0. Exit")


def menu():
    while True:
        print_menu()
        choice = input("Choose an option (1-10): ")

        with my_session() as session:

            # 1. List first 10
            if choice == "1":
                # This is wrong
                first_ten = session.query(User)
                print(first_ten)

            # 2. Find by ID
            elif choice == "2":
                pass

            # 3. Search by first name
            elif choice == "3":
                pass

            # 4. Count all
            elif choice == "4":
                pass

            # 5. Sorted by last name
            elif choice == "5":
                pass

            # 0. Exit
            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Try again.")

        