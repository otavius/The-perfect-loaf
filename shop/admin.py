from django import forms
from django.contrib import admin

# Register your models here.
from .models import Product 


class ProductAdminForm(forms.ModelForm):
    price = forms.DecimalField(max_digits=8, decimal_places=2, min_value=0)

    class Meta:
        model = Product
        exclude = ["price_cents"]

    def __inti__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["price"].initial = self.instance.price

    def save(self, commit=True):
        self.instance.price = self.cleaned_data["price"]
        return super().save(commit=commit)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm
    fields = ["name", "description",  "price", "active", "default_capacity"]
    list_display = ["name", "display_price", "active", "default_capacity"]
    list_editable = ["active"]
    list_filter = ["active"]
    search_fields = ["name"]

    @admin.display(description="Price", ordering="price_cents")
    def display_price(self, obj):
        return f"${obj.price:.2f}"