from flask import Blueprint
from models.agent_model import get_agents

agent_bp = Blueprint("agent", __name__)

@agent_bp.route("/agents")
def agents():
    return {"agents": get_agents()}
