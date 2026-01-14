from flask import Blueprint, render_template, request, redirect, url_for
from models.user_model import validate_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if validate_user(username, password):
            return redirect("/admin/dashboard")   # login ke baad boss panel
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")
