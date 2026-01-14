from flask import Blueprint, render_template, session, redirect, url_for
from services.analytics_service import complaint_count, complaints_by_priority, complaints_by_agent, complaints_last_days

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
    last7 = complaints_last_days(7)

    return render_template('admin_dashboard.html', total=total, by_priority=by_priority, by_agent=by_agent, last7=last7)
