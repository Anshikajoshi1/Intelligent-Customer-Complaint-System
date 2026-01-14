import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app
from models.user_model import register_user
from db.db import set_reset_token

with app.test_client() as c:
    # Test weak signup
    r = c.post('/signup', data={'username':'testpw1','email':'t1@example.com','password':'weak','confirm':'weak'})
    print('/signup weak status', r.status_code)
    print('contains policy error:', b'Password must be at least 8 characters' in r.get_data())

    # Test strong signup
    r2 = c.post('/signup', data={'username':'testpw2','email':'t2@example.com','password':'Strong1Pass','confirm':'Strong1Pass'}, follow_redirects=True)
    print('/signup strong status', r2.status_code)
    print('redirected to profile?', b'Profile' in r2.get_data())

    # Test reset flow
    register_user('resetuser','Reset1Pass','reset@example.com','user')
    set_reset_token('resetuser','resettoken', None)
    rr = c.post('/reset/resettoken', data={'password':'weak','confirm':'weak'})
    print('/reset weak post', rr.status_code, b'Password must be at least 8 characters' in rr.get_data())
    rr2 = c.post('/reset/resettoken', data={'password':'NewStrong1','confirm':'NewStrong1'})
    print('/reset strong post', rr2.status_code, b'Password updated successfully' in rr2.get_data())
