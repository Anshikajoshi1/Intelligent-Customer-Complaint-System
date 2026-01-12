from flask import Blueprint, render_template, request
from services.emotion_detector import detect_priority
from services.workload_balancer import assign_agent
from models.complaint_model import add_complaint

complaint_bp = Blueprint("complaint", __name__)

@complaint_bp.route("/", methods=["GET", "POST"])
def complaint_form():
    if request.method == "POST":
        msg = request.form["complaint"]
        priority = detect_priority(msg)
        agent = assign_agent()

        add_complaint({
            "message": msg,
            "priority": priority,
            "agent": agent["name"]
        })

        return render_template("complaint_form.html", priority=priority)

    return render_template("complaint_form.html")
