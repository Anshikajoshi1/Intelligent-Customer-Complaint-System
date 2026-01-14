from flask import Blueprint, render_template, session, redirect, url_for
from services.analytics_service import complaint_count, complaints_by_priority, complaints_by_agent, complaints_last_days, complaints_by_agent_priority, recent_complaints, top_submitters, top_agents_by_workload

admin_bp = Blueprint("admin", __name__)

@admin_bp.route('/admin/dashboard')
def dashboard():
    # Restrict access to admin only
    role = session.get('role')
    if role != 'admin':
        return redirect(url_for('auth.login'))

    total = complaint_count()
    by_priority = complaints_by_priority()
    by_agent = complaints_by_agent()
    by_agent_priority = complaints_by_agent_priority()
    last7 = complaints_last_days(7)

    recent = recent_complaints(10)
    top_submit = top_submitters(5)
    top_agents = top_agents_by_workload(5)

    return render_template('admin_dashboard.html', total=total, by_priority=by_priority, by_agent=by_agent, by_agent_priority=by_agent_priority, last7=last7, recent=recent, top_submit=top_submit, top_agents=top_agents) 
