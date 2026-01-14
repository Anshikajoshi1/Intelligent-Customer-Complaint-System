from flask import Blueprint, render_template, request, session, redirect, url_for
from services.emotion_detector import detect_priority
from services.workload_balancer import assign_agent
from models.complaint_model import add_complaint, get_complaints_by_user

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/profile', methods=['GET','POST'])
def profile():
    # Require login
    if not session.get('username'):
        return redirect(url_for('auth.login'))

    username = session.get('username')

    if request.method == 'POST':
        msg = request.form.get('complaint')
        if not msg or not msg.strip():
            return render_template('profile.html', error='Please provide a complaint message', complaints=get_complaints_by_user(username))

        priority = detect_priority(msg)
        agent = assign_agent()

        add_complaint({
            'message': msg,
            'priority': priority,
            'agent': agent.get('name') if isinstance(agent, dict) else agent,
            'username': username,
            'status': 'open'
        })

        return render_template('profile.html', submitted=True, priority=priority, complaints=get_complaints_by_user(username))

    # GET
    complaints = get_complaints_by_user(username)
    return render_template('profile.html', complaints=complaints)
