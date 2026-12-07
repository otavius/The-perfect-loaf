from decimal import ROUND_HALF_UP, Decimal

from django.db import models

# Create your models here.
class ProductQuerySet(models.QuerySet):
    def active(self):
        return self.filter(active=True)


class Product(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price_cents = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)
    default_capacity = models.PositiveIntegerField(default=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ProductQuerySet.as_manager()

    class Meta: 
        ordering = ["name"]

    def __str__(self):
        return self.name

    @property
    def price(self):
        return Decimal(self.price_cents) / 100

    @price.setter
    def price(self, dollars):
        cents = Decimal(str(dollars)) * 100
        self.price_cents = int(cents.to_integral_value(rounding=ROUND_HALF_UP))