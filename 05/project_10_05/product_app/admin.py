from django.contrib import admin
from .models import Product

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'in_stock']
    
    actions = ['discount_10_percent']
    def discount_10_percent(self, request, queryset):
        for product in queryset:
            product.price = round(product.price * 0.9, 2)
            product.save()
