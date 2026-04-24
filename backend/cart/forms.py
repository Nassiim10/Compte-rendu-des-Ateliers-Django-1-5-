from django import forms
from .models import CartItem


class CartItemUpdateForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ['quantity']
        widgets = {
            'quantity': forms.NumberInput(attrs={
                'class': 'form-control form-control-sm',
                'min': 1,
            }),
        }
