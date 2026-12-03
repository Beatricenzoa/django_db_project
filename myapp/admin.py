from django.contrib import admin
from myapp.models import Product

admin.site.site_title = "Nova Ventures"
admin.site.site_header = "Nova Management System"
admin.site.index_title= "Nova Management System"

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','code','price','category')
    search_fields = ('name', 'code','category')
    list_filter = ('category',)
    ordering = ('name','-price',)