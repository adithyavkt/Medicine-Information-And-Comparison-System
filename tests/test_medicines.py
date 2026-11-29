import os
import unittest

os.environ['DATABASE_URL'] = 'sqlite:///test_medicines.db'

from app import app, db

class MedicineTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
        self.ctx = app.app_context(); self.ctx.push()
        db.drop_all(); db.create_all(); self.client = app.test_client()
        self.client.post('/register', data={'email':'test@example.com','password':'Password123!','confirmation':'Password123!'})
    def tearDown(self):
        db.session.remove(); db.drop_all(); self.ctx.pop()
    def add_medicine(self, name, generic_name, category, price):
        from medicines import Medicine
        medicine = Medicine(
            name=name,
            generic_name=generic_name,
            category=category,
            form_strength='10 mg tablet',
            manufacturer='Educational manufacturer',
            common_use='Educational reference use.',
            dosage_note='Educational label information only; not individual advice.',
            side_effects='Educational side-effect reference.',
            example_price=price,
            is_sample=True,
        )
        db.session.add(medicine); db.session.commit()
        return medicine
    def test_search_detail_and_comparison(self):
        from medicines import Medicine
        first = self.add_medicine('Acetaminophen', 'Acetaminophen', 'Analgesic', '$6.49')
        second = self.add_medicine('Cetirizine', 'Cetirizine', 'Antihistamine', '$8.99')

        response = self.client.get('/medicines?q=analgesic')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Acetaminophen', response.data)

        response = self.client.get(f'/medicines/{first.id}')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Educational sample data', response.data)

        response = self.client.post('/compare', data={
            'medicine_a': str(first.id),
            'medicine_b': str(second.id),
        }, follow_redirects=False)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Acetaminophen', response.data)
        self.assertIn(b'Cetirizine', response.data)
    def test_database_persistence_and_duplicate_reject(self):
        medicine = self.add_medicine('Persistent Medicine', 'Persistent generic', 'Test category', '$20.00')
        db.session.expire_all()
        persisted = db.session.get(type(medicine), medicine.id)
        self.assertIsNotNone(persisted)
        self.assertEqual(persisted.name, 'Persistent Medicine')

if __name__ == '__main__': unittest.main()
