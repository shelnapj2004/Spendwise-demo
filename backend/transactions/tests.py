from django.test import TestCase

# Create your tests here.
from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Category


class TransactionTests(APITestCase):
    def setUp(self):
        self.a = User.objects.create_user("a@test.com", password="Pass@12345")
        self.b = User.objects.create_user("b@test.com", password="Pass@12345")
        self.cat_a = Category.objects.create(user=self.a, name="Rent", type="expense")

    def _expense(self, amount="100"):
        return {"category": self.cat_a.id, "amount": amount,
                "payment_method": "cash", "date": "2026-12-02"}

    def test_requires_login(self):
        self.assertEqual(self.client.get("/api/expenses").status_code, 401)

    def test_create_expense(self):
        self.client.force_authenticate(self.a)
        r = self.client.post("/api/expenses", self._expense(), format="json")
        self.assertEqual(r.status_code, 201)

    def test_rejects_negative_amount(self):
        self.client.force_authenticate(self.a)
        r = self.client.post("/api/expenses", self._expense("-5"), format="json")
        self.assertEqual(r.status_code, 400)

    def test_user_cannot_see_other_users_data(self):
        self.client.force_authenticate(self.a)
        self.client.post("/api/expenses", self._expense(), format="json")
        self.client.force_authenticate(self.b)
        r = self.client.get("/api/expenses")
        self.assertEqual(len(r.json()), 0)