import getpass
from sqlalchemy import func

from app import app, db
from auth import User


def create_admin():
    print("Create the first administrator account.")
    email = input("Admin email: ").strip().lower()
    password = getpass.getpass("Admin password: ")
    confirmation = getpass.getpass("Confirm admin password: ")

    if "@" not in email or len(email) > 180:
        raise ValueError("Enter a valid email address.")
    if len(password) < 12:
        raise ValueError("The admin password must be at least 12 characters.")
    if password != confirmation:
        raise ValueError("Passwords do not match.")

    with app.app_context():
        existing_admin = db.session.scalar(db.select(User).where(User.role == "admin").limit(1))
        if existing_admin:
            print("An administrator account already exists. No new administrator was created.")
            return

        existing = db.session.scalar(db.select(User).where(func.lower(User.email) == email))
        if existing:
            raise ValueError("That email is already registered as a normal user. Use a different email.")

        admin = User(email=email, role="admin")
        admin.set_password(password)
        db.session.add(admin)
        db.session.commit()
        print("Administrator account created securely.")


if __name__ == "__main__":
    create_admin()
