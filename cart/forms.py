from django import forms

from .cart import MAX_QUANTITY


class CartAddForm(forms.Form):
    quantity = forms.IntegerField(
        label="Количество", min_value=1, max_value=MAX_QUANTITY, initial=1
    )
