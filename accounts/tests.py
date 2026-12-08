

# Create your tests here.
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class SignupTests(TestCase):
    def test_signup_saves_name_and_phone(self):
        self.client.post(reverse("account_signup"), {
            "email": "sam@example.com",
            "password1": "Sup3r-secret-pw",
            "password2": "Sup3r-secret-pw",
            "name": "Sam Baker",
            "phone": "555-0100",
        })
        user = get_user_model().objects.get(email="sam@example.com")
        self.assertEqual(user.name, "Sam Baker")
        self.assertEqual(user.phone, "555-0100")
        self.assertFalse(user.is_staff)