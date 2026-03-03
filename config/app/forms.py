from django import forms
from .models import Category, Car


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ['owner']


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'