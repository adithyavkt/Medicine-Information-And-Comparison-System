from datetime import datetime
import bcrypt
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import func
from database import db

bp = Blueprint("auth", __name__)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(180), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    def check_password(self, password):
        return bcrypt.checkpw(password.encode(), self.password_hash.encode())

class SearchHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False)
    query = db.Column(db.String(200), nullable=False)
    result_count = db.Column(db.Integer, nullable=False, default=0)
    searched_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


def current_user():
    if session.get("user_id"):
        return db.session.get(User, session["user_id"])
    return None

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirmation = request.form.get("confirmation", "")
        if "@" not in email or len(email) > 180:
            flash("Enter a valid email address.", "danger")
        elif len(password) < 8:
            flash("Password must be at least 8 characters.", "danger")
        elif password != confirmation:
            flash("Passwords do not match.", "danger")
        elif db.session.scalar(db.select(User).where(func.lower(User.email) == email)):
            flash("An account already exists with that email.", "danger")
        else:
            user = User(email=email, role="user")
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            session.clear()
            session["user_id"] = user.id
            session.permanent = True
            return redirect(url_for("medicines.dashboard"))
    return render_template("auth/register.html")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = db.session.scalar(db.select(User).where(func.lower(User.email) == email))
        if not user or not user.check_password(password) or user.role != "user":
            flash("We could not verify those details.", "danger")
        else:
            session.clear()
            session["user_id"] = user.id
            session.permanent = True
            return redirect(url_for("medicines.dashboard"))
    return render_template("auth/login.html")

@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
