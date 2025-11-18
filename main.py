from userseeding import UserSeedingService
from menu import menu as my_console_menu


"""
You are missing:
database_url in base.py
Columns in the user class
Creation of the databases
    use alembic init and upgrade

For the console menu you have to provide five functions:

1. List first 10 users
2. Find user by ID
3. Search users by first name
4. Count total number of users
5. List users sorted by last name

"""

if __name__ == '__main__':
    try:
        UserSeedingService.seed_users()
        my_console_menu()
    except Exception as e:
        print("⚠️⚠️⚠️⚠️⚠️⚠️ FIX YOUR ERROR ⚠️⚠️⚠️⚠️⚠️⚠️")
        print(e)
        