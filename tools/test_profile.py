import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.user_model import register_user
from app import app

# ensure test user
register_user('user_test','userpass','user@test.com','user')

with app.test_client() as c:
    resp = c.post('/login', data={'username':'user_test','password':'userpass'}, follow_redirects=False)
    print('login', resp.status_code, resp.headers.get('Location'))

    # submit a complaint via profile
    r = c.post('/profile', data={'complaint': 'My order never arrived'}, follow_redirects=True)
    print('/profile POST', r.status_code)

    # fetch profile page
    p = c.get('/profile')
    print('/profile GET', p.status_code, 'len', len(p.get_data()))
    print("contains 'order never arrived'", b'order never arrived' in p.get_data())
