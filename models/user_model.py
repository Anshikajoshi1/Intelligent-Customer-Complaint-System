from db.db import users

def validate_user(username, password):
    for user in users:
        if user["username"] == username and user["password"] == password:
            return True
    return False
