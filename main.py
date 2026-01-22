import json
import os
import getpass

FILE_NAME = "password.json"

def load_password():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []
    
def save_password(passwords):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(passwords, file, indent=4)

def add_password(passwords):
    service = input("Service name: ")
    username = input("Username or email: ")
    password = getpass.getpass("Password: ")

    passwords.append({
        "service": service,
        "username": username,
        "password": password
    })

    save_password(passwords)
    print("Password saved successfully!")