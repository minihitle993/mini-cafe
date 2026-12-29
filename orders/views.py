from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from cart.cart import Cart

from .forms import OrderForm
from .models import Order, OrderItem


def order_create(request):
    cart = Cart(request)
    items = list(cart)
    if not items:
        return redirect("cart:detail")

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            # Заказ и позиции сохраняются вместе: либо всё, либо ничего
            with transaction.atomic():
                order = form.save()
                for item in items:
                    OrderItem.objects.create(
                        order=order,
                        dish=item["dish"],
                        price=item["price"],
                        quantity=item["quantity"],
                    )
            cart.clear()
            request.session["last_order_id"] = order.pk
            # Редирект, чтобы обновление страницы не создало второй заказ
            return redirect("orders:success")
    else:
        form = OrderForm()

    context = {"form": form, "items": items, "total": cart.get_total()}
    return render(request, "orders/create.html", context)


def order_success(request):
    order_id = request.session.get("last_order_id")
    if order_id is None:
        return redirect("menu:list")
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "orders/success.html", {"order": order})
