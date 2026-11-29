import os
import unittest

os.environ['DATABASE_URL'] = 'sqlite:///test_medicines.db'

from app import app, db
from auth import User


class AdminTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
        self.ctx = app.app_context()
        self.ctx.push()
        db.drop_all()
        db.create_all()
        self.client = app.test_client()

        self.admin = User(email='admin@example.com', role='admin')
        self.admin.set_password('ChangeMe123!')
        self.normal_user = User(email='normal@example.com', role='user')
        self.normal_user.set_password('Password123!')
        db.session.add_all([self.admin, self.normal_user])
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def login_admin(self):
        return self.client.post('/admin/login', data={
            'email': 'admin@example.com',
            'password': 'ChangeMe123!',
        }, follow_redirects=False)

    def medicine_data(self, name='Sample Medicine'):
        return {
            'name': name,
            'generic_name': 'Sample generic',
            'category': 'Educational category',
            'form_strength': '10 mg tablet',
            'manufacturer': 'Sample manufacturer',
            'common_use': 'Educational reference use.',
            'dosage_note': 'Educational label information only; not individual advice.',
            'side_effects': 'Potential effects vary.',
            'example_price': '$10.00',
            'is_sample': '1',
        }

    def test_admin_login_and_console(self):
        response = self.login_admin()
        self.assertEqual(response.status_code, 302)
        response = self.client.get('/admin')
        self.assertEqual(response.status_code, 200)

    def test_normal_user_cannot_access_admin_pages(self):
        with self.client.session_transaction() as session:
            session['admin_id'] = self.normal_user.id
        response = self.client.get('/admin', follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login', response.headers['Location'])

    def test_medicine_add_edit_delete_and_user_view(self):
        self.login_admin()

        response = self.client.post('/admin/medicines/new', data=self.medicine_data(), follow_redirects=False)
        self.assertEqual(response.status_code, 302)

        from medicines import Medicine
        medicine = db.session.scalar(db.select(Medicine).where(Medicine.name == 'Sample Medicine'))
        self.assertIsNotNone(medicine)

        updated = self.medicine_data('Updated Medicine')
        updated['example_price'] = '$12.00'
        response = self.client.post(f'/admin/medicines/{medicine.id}/edit', data=updated, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        db.session.expire_all()
        medicine = db.session.get(Medicine, medicine.id)
        self.assertEqual(medicine.name, 'Updated Medicine')
        self.assertEqual(medicine.example_price, '$12.00')

        response = self.client.post(f'/admin/medicines/{medicine.id}/delete', follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIsNone(db.session.get(Medicine, medicine.id))

        response = self.client.get('/admin/users')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'normal@example.com', response.data)


if __name__ == '__main__':
    unittest.main()
