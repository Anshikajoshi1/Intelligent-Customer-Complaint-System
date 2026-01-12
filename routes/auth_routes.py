from flask import Blueprint, render_template, request
from models.user_model import validate_user

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if validate_user(request.form["username"], request.form["password"]):
            return "Login Success"
        return "Invalid Login"
    return render_template("login.html")
