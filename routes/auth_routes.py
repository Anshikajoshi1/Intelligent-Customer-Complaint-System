import re
import secrets
from datetime import datetime, timedelta
from flask import Blueprint, render_template, request, redirect, url_for, session
from models.user_model import validate_user, register_user
from db.db import set_reset_token, get_user_by_token, update_user_password, clear_reset_token, get_user_by_email, get_user
from werkzeug.security import generate_password_hash

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = get_user(username)
        if not user:
            return render_template("login.html", error="Invalid credentials")

        if not validate_user(username, password):
            return render_template("login.html", error="Invalid credentials")

        session["username"] = username
        session["role"] = user.get("role", "user")

        # Redirect based on role
        if session["role"] == "admin":
            return redirect(url_for("admin.dashboard"))
        if session["role"] == "team":
            return redirect(url_for("team.team_dashboard"))
        return redirect(url_for("profile.profile"))

    return render_template("login.html")


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm = request.form.get("confirm")

        if not username or not password:
            return render_template("signup.html", error="Provide username and password")

        # Username: letters only restriction
        if not re.match(r'^[A-Za-z]+$', username):
            return render_template("signup.html", error="Username must contain letters only (A–Z)")

        if password != confirm:
            return render_template("signup.html", error="Passwords do not match")

        # Password rules: at least 8 chars, must include uppercase, lowercase and a number
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$', password):
            return render_template("signup.html", error="Password must be at least 8 characters long and include uppercase, lowercase letters and a number.")

        created = register_user(username, password, email, role='user')
        if not created:
            return render_template("signup.html", error="Username already exists")

        session["username"] = username
        session["role"] = 'user'
        return redirect(url_for("profile.profile"))

    return render_template("signup.html")


@auth_bp.route('/forgot', methods=['GET','POST'])
def forgot_password():
    if request.method == 'POST':
        identifier = request.form.get('identifier')
        # allow username or email
        user = get_user(identifier) or get_user_by_email(identifier)
        if not user:
            return render_template('forgot.html', error='No user found with that username/email')

        token = secrets.token_urlsafe(32)
        expiry = datetime.utcnow() + timedelta(hours=1)
        set_reset_token(user['username'], token, expiry)

        # In production you would email the link. For now, show it to the user on the page for testing.
        link = url_for('auth.reset_password', token=token, _external=True)
        return render_template('forgot.html', info='Password reset link generated', link=link)

    return render_template('forgot.html')


@auth_bp.route('/seed/team', methods=['GET'])
def seed_team():
    # Create a test team member for development; only allowed in debug mode
    from flask import current_app
    if not current_app.debug:
        return "Not allowed", 403

    created = register_user('team1', 'team1pass', 'team1@example.com', role='team')
    return f"team1 created: {created}. Use username=team1 password=team1pass"


@auth_bp.route('/seed/admin', methods=['GET'])
def seed_admin():
    from flask import current_app
    if not current_app.debug:
        return "Not allowed", 403

    created = register_user('admin1', 'admin1pass', 'admin1@example.com', role='admin')
    return f"admin1 created: {created}. Use username=admin1 password=admin1pass"


@auth_bp.route('/reset/<token>', methods=['GET','POST'])
def reset_password(token):
    user = get_user_by_token(token)
    if not user:
        return render_template('reset_password.html', error='Invalid or expired token')

    # check expiry
    expiry = user.get('reset_expiry')
    if not expiry:
        return render_template('reset_password.html', error='Invalid or expired token')

    if isinstance(expiry, str):
        try:
            expiry_dt = datetime.fromisoformat(expiry)
        except Exception:
            expiry_dt = None
    else:
        expiry_dt = expiry

    if not expiry_dt or expiry_dt < datetime.utcnow():
        return render_template('reset_password.html', error='Token has expired')

    if request.method == 'POST':
        password = request.form.get('password')
        confirm = request.form.get('confirm')
        if not password or password != confirm:
            return render_template('reset_password.html', error='Passwords do not match')

        # Password strength check (same policy as signup)
        if not re.match(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$', password):
            return render_template('reset_password.html', error='Password must be at least 8 characters long and include uppercase, lowercase letters and a number.')

        pw_hash = generate_password_hash(password)
        update_user_password(user['username'], pw_hash)
        # clear the reset token and show success
        clear_reset_token(user['username'])
        return render_template('reset_password.html', success='Password updated successfully')
@auth_bp.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("auth.login"))
