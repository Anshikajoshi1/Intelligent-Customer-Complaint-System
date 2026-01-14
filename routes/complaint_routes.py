from flask import Blueprint, render_template, request, session, redirect, url_for
from services.emotion_detector import detect_priority
from services.workload_balancer import assign_agent
from models.complaint_model import add_complaint

complaint_bp = Blueprint("complaint", __name__)

@complaint_bp.route("/", methods=["GET", "POST"])
def complaint_form():
    # Require login
    if not session.get("username"):
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        msg = request.form.get("complaint")
        priority = detect_priority(msg)
        agent = assign_agent()

        add_complaint({
            "message": msg,
            "priority": priority,
            "agent": agent.get("name") if isinstance(agent, dict) else agent,
            "username": session.get("username")
        })

        # Only show the computed priority to team members or admins
        if session.get("role") in ("team", "admin"):
            return render_template("complaint_form.html", priority=priority, submitted=True)
        return render_template("complaint_form.html", submitted=True)

    return render_template("complaint_form.html")
