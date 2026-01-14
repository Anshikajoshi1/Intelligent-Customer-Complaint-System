from flask import Blueprint, render_template, session, redirect, url_for
from models.complaint_model import fetch_all_complaints

team_bp = Blueprint("team", __name__)

@team_bp.route('/team/complaints')
def team_dashboard():
    # allow only team members or admin
    role = session.get('role')
    if role not in ('team', 'admin'):
        return redirect(url_for('auth.login'))

    complaints = fetch_all_complaints()
    return render_template('team_dashboard.html', complaints=complaints)