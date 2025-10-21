from django import forms
from .models import Car

class CarFilterForm(forms.Form):
    brand = forms.ChoiceField(choices=[('', 'Любая марка')] + Car.BRAND_CHOICES, required=False)
    min_price = forms.IntegerField(required=False, label='Цена от')
    max_price = forms.IntegerField(required=False, label='Цена до')
    search = forms.CharField(required=False, label='Поиск по модели')
