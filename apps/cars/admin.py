from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'price', 'mileage')
    list_filter = ('brand', 'year', 'body_type')
    search_fields = ('model', 'brand')
    ordering = ('-year',)
