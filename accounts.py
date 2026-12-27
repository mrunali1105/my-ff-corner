
import csv
import os
import hashlib
import secrets
import hmac

# ---------------- FILE PATH ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ACCOUNT_FILE = os.path.join(BASE_DIR, "accounts.csv")


# ---------------- CREATE CSV FILE ----------------

def create_account_file():

    if not os.path.exists(ACCOUNT_FILE):

        with open(
            ACCOUNT_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Username",
                "Email",
                "Salt",
                "Password"
            ])


# ---------------- PASSWORD HASHING ----------------

def hash_password(password, salt):

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        310000
    )

    return hashed.hex()


# ---------------- REGISTER ACCOUNT ----------------

def register_user(username, email, password):

    create_account_file()

    username = username.strip()
    email = email.strip().lower()

    if len(username) < 3:
        return False, "Username must have at least 3 characters."

    if not email or "@" not in email or "." not in email:
        return False, "Please enter a valid email."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    # Check existing accounts

    with open(
        ACCOUNT_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["Username"].lower() == username.lower():
                return False, "This username is already registered."

            if row["Email"].lower() == email:
                return False, "This email is already registered."

    # Create password hash

    salt = secrets.token_hex(16)

    password_hash = hash_password(
        password,
        salt
    )

    # Save new account

    with open(
        ACCOUNT_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            username,
            email,
            salt,
            password_hash
        ])

    return True, "Account created successfully! ♡"


# ---------------- LOGIN ACCOUNT ----------------

def login_user(username_or_email, password):

    create_account_file()

    username_or_email = username_or_email.strip()

    with open(
        ACCOUNT_FILE,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            if (
                row["Username"].lower() == username_or_email.lower()
                or row["Email"].lower() == username_or_email.lower()
            ):

                entered_hash = hash_password(
                    password,
                    row["Salt"]
                )

                if hmac.compare_digest(
                    entered_hash,
                    row["Password"]
                ):

                    user = {
                        "username": row["Username"],
                        "email": row["Email"]
                    }

                    return True, user

                else:
                    return False, "Incorrect password."

    return False, "Account not found."
