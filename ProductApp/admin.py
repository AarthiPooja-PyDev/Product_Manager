from django.contrib import admin
from .models import ProductDetails

# Register your models here.
# admin.site.register(ProductDetails)
@admin.register(ProductDetails)
class Adminproduct(admin.ModelAdmin):
    list_display=('name', 'price', 'Description', 'Type')
    list_filter=('name', 'price', 'Description', 'Type')
    search_fields=('name', 'price', 'Description', 'Type')