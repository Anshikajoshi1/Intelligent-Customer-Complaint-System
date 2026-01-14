import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app
from models.user_model import register_user

# Create admin if not exists
register_user('admin_test','adminpass','admin@test.com','admin')

with app.test_client() as c:
    resp = c.post('/login', data={'username':'admin_test','password':'adminpass'}, follow_redirects=False)
    print('Login POST status:', resp.status_code)
    # follow redirects if any
    if resp.status_code in (301,302):
        loc = resp.headers.get('Location')
        print('login redirected to', loc)
    r = c.get('/admin/dashboard')
    print('/admin/dashboard status', r.status_code)
    if r.status_code == 200:
        print('dashboard content length', len(r.get_data()))
    else:
        print('dashboard response headers', r.headers)
