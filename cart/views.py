from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from menu.models import Dish

from .cart import Cart
from .forms import CartAddForm


def cart_detail(request):
    cart = Cart(request)
    context = {"items": list(cart), "total": cart.get_total()}
    return render(request, "cart/detail.html", context)


@require_POST
def cart_add(request, dish_id):
    dish = get_object_or_404(Dish, pk=dish_id, is_available=True)
    form = CartAddForm(request.POST)
    if form.is_valid():
        Cart(request).add(dish, form.cleaned_data["quantity"])
    return redirect("cart:detail")


@require_POST
def cart_decrease(request, dish_id):
    dish = get_object_or_404(Dish, pk=dish_id)
    Cart(request).decrease(dish)
    return redirect("cart:detail")


@require_POST
def cart_remove(request, dish_id):
    dish = get_object_or_404(Dish, pk=dish_id)
    Cart(request).remove(dish)
    return redirect("cart:detail")
