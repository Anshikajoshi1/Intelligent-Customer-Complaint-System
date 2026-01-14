from db.db import create_user, get_user
from werkzeug.security import generate_password_hash, check_password_hash


def validate_user(username, password):
    user = get_user(username)
    if not user:
        return False
    return check_password_hash(user["password"], password)


def register_user(username, password, email=None, role='user'):
    pw_hash = generate_password_hash(password)
    return create_user(username, pw_hash, email, role)
