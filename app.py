from flask import Flask, redirect
from routes.auth_routes import auth_bp
from routes.complaint_routes import complaint_bp
from routes.agent_routes import agent_bp
from routes.team_routes import team_bp
from routes.analytics_routes import admin_bp

app = Flask(__name__)
app.secret_key = "secret123"

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(complaint_bp)
app.register_blueprint(agent_bp)
app.register_blueprint(team_bp)
app.register_blueprint(admin_bp)

# Default route → Login page
@app.route("/")
def home():
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)

