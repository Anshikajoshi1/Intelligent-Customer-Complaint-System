from flask import Flask
from routes.auth_routes import auth_bp
from routes.complaint_routes import complaint_bp
from routes.agent_routes import agent_bp
from routes.analytics_routes import analytics_bp

app = Flask(__name__)
app.secret_key = "secret123"

app.register_blueprint(auth_bp)
app.register_blueprint(complaint_bp)
app.register_blueprint(agent_bp)
app.register_blueprint(analytics_bp)

if __name__ == "__main__":
    app.run(debug=True)
