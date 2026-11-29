import os
import unittest

os.environ['DATABASE_URL'] = 'sqlite:///test_medicines.db'

from app import app, db

class AuthTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
        self.ctx = app.app_context(); self.ctx.push()
        self.client = app.test_client()
        db.drop_all(); db.create_all()
    def tearDown(self):
        db.session.remove(); db.drop_all(); self.ctx.pop()
    def test_registration_and_login(self):
        response = self.client.post('/register', data={'email':'maya@example.com','password':'Password123!','confirmation':'Password123!'}, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.client.post('/logout', follow_redirects=False)
        response = self.client.post('/login', data={'email':'maya@example.com','password':'Password123!'}, follow_redirects=False)
        self.assertEqual(response.status_code, 302)

if __name__ == '__main__': unittest.main()
