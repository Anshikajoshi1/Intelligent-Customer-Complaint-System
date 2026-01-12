from flask import Blueprint
from services.analytics_service import complaint_count

analytics_bp = Blueprint("analytics", __name__)

@analytics_bp.route("/analytics")
def analytics():
    return {"total_complaints": complaint_count()}
