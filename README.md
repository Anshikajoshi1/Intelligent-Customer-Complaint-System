# Intelligent Customer Complaint Management & Analytics System ✅

A compact Flask application for collecting customer complaints, detecting priority (LOW / MEDIUM / HIGH), routing to agents, and providing admin and team dashboards with analytics (charts and trends).

---

## Features 🔧
- User sign-up / login (passwords stored securely with hashing)
- Forgot-password flow (reset token, local testing link)
- Complaint submission UI (large centered complaint box)
- Automatic priority detection (rule-based: LOW / MEDIUM / HIGH)
- Role-based access: **normal users**, **team members**, **admins**
- Team dashboard: view complaints and their priorities
- Admin dashboard: charts (pie, bar, line) showing priorities, agent counts, trends (Chart.js)
- Simple sqlite persistence (db/app.db)

---

## Project layout 📁
Key files and folders:

- `app.py` — Flask app entrypoint and blueprint registration
- `routes/` — route blueprints (auth, complaint, team, admin/analytics)
- `models/` — models for users, complaints, agents
- `services/` — emotion detector (priority), workload balancer, analytics
- `db/` — sqlite helpers and schema (`db.py`)
- `templates/` — Jinja2 HTML templates
- `static/` — CSS and JS assets

---

## Requirements & quick setup ⚙️
(Assumes Python 3.8+)

1. Create & activate a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install minimal dependencies

```bash
pip install flask werkzeug
```

Note: The project uses Chart.js via CDN for the admin charts (no npm build required).

---

## Initialize & run the app ▶️

```bash
# Start the app (debug mode enabled by default)
python app.py
```

Open http://127.0.0.1:5000 in your browser.

---

## Creating admin and team users 🛠️
There are two easy ways to create admin / team test users:

1) Debug seed routes (recommended for local dev)
- Create a team member: open http://127.0.0.1:5000/seed/team
- Create an admin: open http://127.0.0.1:5000/seed/admin

These routes are only allowed when Flask is running in debug mode.

2) Programmatically with Python

```python
from models.user_model import register_user
# create a team member
register_user('team1','team1pass','team1@example.com','team')
# create an admin
register_user('admin1','admin1pass','admin1@example.com','admin')
```

3) Edit directly in the SQLite DB (sqlite3 CLI or GUI)
- Open DB: `sqlite3 db/app.db`
- Promote an existing user: `UPDATE users SET role = 'team' WHERE username = 'alice';`

---

## How role-based access works 🔐
- Normal users: can only file complaints (no priority shown to them)
- Team members: can see a **Team Dashboard** (`/team/complaints`) listing complaints with priorities
- Admins: can view an **Admin Dashboard** (`/admin/dashboard`) with charts and system stats

Login redirects based on role (admin → admin dashboard, team → team dashboard, normal → complaint form).

---

## How priority detection works (quick note) 🧠
- Implemented in `services/emotion_detector.py` using simple weighted keyword rules, punctuation, and capitalization indicators.
- Outputs `LOW`, `MEDIUM`, or `HIGH` and is used when complaints are saved.
- You can tune thresholds and keyword lists in that file or we can expose them to a config later.

---

## Testing & quick utilities 🧪
- Sample priority checks: `python tools/priority_check.py`
- To add sample complaints for the dashboard, use `db.db.add_complaint_record(...)` from a Python prompt or submit complaints via the UI.

---

## Notes & next steps 💡
- Reset links are shown on the page for local testing; in production you should send them via email using SMTP or an email API provider.
- Consider adding unit tests and a `requirements.txt` for reproducible installs.
- If you want, I can add an admin UI to manage roles and tune priority rules from the dashboard.

---

If you want, I can commit these README changes and add a `requirements.txt` and a few unit tests—which would you like next?
