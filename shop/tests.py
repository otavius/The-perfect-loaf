from django.test import TestCase
from django.urls import reverse

from .models import Product
# Create your tests here.

class MenuPageTest(TestCase):
    def test_shows_active_products_only(self):
        Product.objects.create(name="Sourdough", price_cents=950, active=True)
        Product.objects.create(name="Cinnamon rolls", price_cents=234, active=True)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Sourdough")
        self.assertContains(response, "$9.50")
        self.assertContains(response, "Cinnamon rolls")