import os
from flask import Flask, jsonify, render_template
from flask_wtf import CSRFProtect
from dotenv import load_dotenv

load_dotenv()

from config import Config
from database import db, init_database
from auth import bp as auth_bp, User
from medicines import bp as main_bp, Medicine
from admin import bp as admin_bp

app = Flask(__name__)
app.config.from_object(Config)
CSRFProtect(app)

init_database(app)
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(admin_bp)

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", resource="Page"), 404

@app.context_processor
def utility():
    from auth import current_user
    user = current_user()
    admin = db.session.get(User, app.config.get("TEST_ADMIN_ID")) if app.config.get("TEST_ADMIN_ID") else None
    if not admin:
        admin_id = __import__('flask').session.get("admin_id")
        admin = db.session.get(User, admin_id) if admin_id else None
    return {"current_user": user, "current_admin": admin}

if __name__ == "__main__":
    app.run(debug=True)
