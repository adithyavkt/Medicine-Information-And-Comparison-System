import os
from functools import wraps
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import func
from database import db
from auth import User, current_user
from medicines import Medicine

bp = Blueprint("admin", __name__, url_prefix="/admin")

def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        admin_id = session.get("admin_id")
        if not admin_id:
            return redirect(url_for("admin.admin_login"))
        admin = db.session.get(User, admin_id)
        if not admin or admin.role != "admin":
            session.pop("admin_id", None)
            return redirect(url_for("admin.admin_login"))
        return view(*args, **kwargs)
    return wrapped

@bp.route("/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = db.session.scalar(db.select(User).where(func.lower(User.email) == email))
        if not user or not user.check_password(password) or user.role != "admin":
            flash("Invalid administrator credentials.", "danger")
        else:
            session["admin_id"] = user.id
            return redirect(url_for("admin.admin_dashboard"))
    return render_template("admin/login.html")

@bp.route("/logout", methods=["POST"])
def admin_logout():
    session.pop("admin_id", None)
    return redirect(url_for("admin.admin_login"))

@bp.route("", strict_slashes=False)
@admin_required
def admin_dashboard():
    medicines = db.session.execute(db.select(Medicine).order_by(Medicine.name)).scalars().all()
    users = db.session.execute(db.select(User).order_by(User.email)).scalars().all()
    return render_template("admin/dashboard.html", medicines=medicines, users=users)

@bp.route("/medicines/new", methods=["GET", "POST"])
@admin_required
def medicine_new():
    if request.method == "POST":
        values = {key: request.form.get(key, "").strip() for key in ("name", "generic_name", "category", "form_strength", "manufacturer", "common_use", "dosage_note", "side_effects", "example_price")}
        values["is_sample"] = request.form.get("is_sample") == "1"
        if any(not value for value in values.values()):
            flash("Complete every medicine field.", "danger")
        else:
            medicine = Medicine(**values)
            db.session.add(medicine)
            db.session.commit()
            flash("Medicine created.", "success")
            return redirect(url_for("admin.admin_dashboard"))
    return render_template("admin/medicine_form.html", medicine=None)

@bp.route("/medicines/<int:medicine_id>/edit", methods=["GET", "POST"])
@admin_required
def medicine_edit(medicine_id):
    medicine = db.session.get(Medicine, medicine_id)
    if not medicine:
        return render_template("404.html", resource="Medicine"), 404
    if request.method == "POST":
        for key in ("name", "generic_name", "category", "form_strength", "manufacturer", "common_use", "dosage_note", "side_effects", "example_price"):
            setattr(medicine, key, request.form.get(key, "").strip())
        medicine.is_sample = request.form.get("is_sample") == "1"
        if any(not getattr(medicine, key) for key in ("name", "generic_name", "category", "form_strength", "manufacturer", "common_use", "dosage_note", "side_effects", "example_price")):
            flash("Complete every medicine field.", "danger")
        else:
            db.session.commit()
            flash("Medicine updated.", "success")
            return redirect(url_for("admin.admin_dashboard"))
    return render_template("admin/medicine_form.html", medicine=medicine)

@bp.route("/medicines/<int:medicine_id>/delete", methods=["POST"])
@admin_required
def medicine_delete(medicine_id):
    medicine = db.session.get(Medicine, medicine_id)
    if not medicine:
        return render_template("404.html", resource="Medicine"), 404
    db.session.delete(medicine)
    db.session.commit()
    flash("Medicine deleted.", "success")
    return redirect(url_for("admin.admin_dashboard"))

@bp.route("/users")
@admin_required
def users():
    users = db.session.execute(db.select(User).order_by(User.email)).scalars().all()
    return render_template("admin/users.html", users=users)
