from models.user import User
from storage.file_manager import save_users


def sign_up(users):
    username = input("Enter username: ")
    password = input("Enter password: ")
    confirm = input("Confirm password: ")

    if password != confirm:
        print("Passwords do not match!")
        return

    user = User(username, password)
    users[user.id] = user

    save_users(users)

    print("User registered successfully!")
    print(f"Your User ID: {user.id}")


def log_in(users):
    user_id = input("Enter User ID: ")
    password = input("Enter password: ")

    user = users.get(user_id)

    if user and user.password == password:
        print("Login successful!")
        return user

    print("Invalid credentials!")
    return None
