from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from database import check_username


def username_check(username):
    if not username:
        return False, "Enter a username"
    elif len(username) < 3:
        return False, "Username must contain at least 3 characters."
    elif len(username) > 30:
        return False, "Username cannot exceed 30 characters."
    elif not username.replace("_", "").isalnum():
        return False, "Username contains invalid character."
    elif check_username(username):
        return False, "Username already exists"
    else:
        return True, None


def password_check(password, confirm):
    if not password:
        return False, "Enter a password."
    elif len(password) < 8 or len(password) > 16:
        return False, "Password must be between 8 to 16 characters."
    elif not password.strip():
        return False, "Password cannot be empty and contain blank spaces."
    elif not confirm:
        return False, "Confirm your password."
    elif password != confirm:
        return False, "Password don't match."
    else:
        hashed_password = password_hasher(password)
        return True, hashed_password


def password_hasher(password):
    hasher = PasswordHasher()
    password_hash = hasher.hash(password)
    return password_hash


def verify_password(hashed_password, typed_password):
    hasher = PasswordHasher()
    try:
        return hasher.verify(hashed_password, typed_password)
    except VerifyMismatchError:
        return False
