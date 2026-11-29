from datetime import datetime
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import or_
from database import db
from auth import SearchHistory, current_user

bp = Blueprint("medicines", __name__)

class Medicine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    generic_name = db.Column(db.String(120), nullable=False, default="")
    category = db.Column(db.String(80), nullable=False, default="")
    form_strength = db.Column(db.String(120), nullable=False)
    manufacturer = db.Column(db.String(120), nullable=False)
    common_use = db.Column(db.Text, nullable=False)
    dosage_note = db.Column(db.Text, nullable=False)
    side_effects = db.Column(db.Text, nullable=False)
    example_price = db.Column(db.String(20), nullable=False)
    is_sample = db.Column(db.Boolean, nullable=False, default=False)

@bp.route("/")
def index():
    user = current_user()
    if user:
        return redirect(url_for("medicines.dashboard"))
    return redirect(url_for("auth.login"))

@bp.route("/dashboard")
def dashboard():
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    history = db.session.execute(db.select(SearchHistory).where(SearchHistory.user_id == user.id).order_by(SearchHistory.searched_at.desc()).limit(5)).scalars().all()
    return render_template("medicines/dashboard.html", user=user, history=history)

@bp.route("/medicines")
def search():
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    query = request.args.get("q", "").strip()
    medicines = []
    if query:
        pattern = f"%{query}%"
        medicines = db.session.execute(db.select(Medicine).where(or_(Medicine.name.ilike(pattern), Medicine.generic_name.ilike(pattern), Medicine.category.ilike(pattern), Medicine.manufacturer.ilike(pattern))).order_by(Medicine.name)).scalars().all()
        entry = SearchHistory(user_id=user.id, query=query, result_count=len(medicines), searched_at=datetime.utcnow())
        db.session.add(entry)
        db.session.commit()
    return render_template("medicines/search.html", medicines=medicines, query=query)

@bp.route("/medicines/<int:medicine_id>")
def detail(medicine_id):
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    medicine = db.session.get(Medicine, medicine_id)
    if not medicine:
        return render_template("404.html", resource="Medicine"), 404
    return render_template("medicines/detail.html", medicine=medicine)

@bp.route("/compare", methods=["GET", "POST"])
def compare():
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    medicines = db.session.execute(db.select(Medicine).order_by(Medicine.name)).scalars().all()
    selected = None
    if request.method == "POST":
        ids = request.form.get("medicine_a", ""), request.form.get("medicine_b", "")
        if len(set(ids)) != 2:
            flash("Select two different medicines to compare.", "danger")
        else:
            try:
                a = db.session.get(Medicine, int(ids[0]))
                b = db.session.get(Medicine, int(ids[1]))
            except (TypeError, ValueError):
                a = b = None
            if not a or not b:
                return render_template("404.html", resource="Medicine"), 404
            selected = (a, b)
    return render_template("medicines/compare.html", medicines=medicines, selected=selected)

@bp.route("/history")
def history():
    user = current_user()
    if not user:
        return redirect(url_for("auth.login"))
    entries = db.session.execute(db.select(SearchHistory).where(SearchHistory.user_id == user.id).order_by(SearchHistory.searched_at.desc())).scalars().all()
    return render_template("medicines/history.html", entries=entries)
