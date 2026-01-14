from flask import Flask, redirect, url_for
from routes.auth_routes import auth_bp
from routes.agent_routes import agent_bp
from routes.team_routes import team_bp
from routes.analytics_routes import admin_bp
from routes.profile_routes import profile_bp

app = Flask(__name__)
app.secret_key = "secret123"

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(agent_bp)
app.register_blueprint(team_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(profile_bp)

# Default route -> Profile (profile redirects to login if not authenticated)
@app.route("/")
def home():
    return redirect(url_for('profile.profile'))

if __name__ == "__main__":
    app.run(debug=True)

