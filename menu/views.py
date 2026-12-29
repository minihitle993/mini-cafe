from django.shortcuts import get_object_or_404, render

from cart.forms import CartAddForm

from .models import Category, Dish

SORT_OPTIONS = {
    "price": "price",
    "-price": "-price",
}


def dish_list(request, category_id=None):
    category = None
    dishes = Dish.objects.filter(is_available=True).select_related("category")

    if category_id is not None:
        category = get_object_or_404(Category, pk=category_id)
        dishes = dishes.filter(category=category)

    query = request.GET.get("q", "").strip()
    if query:
        # В SQLite поиск без учёта регистра не работает для кириллицы,
        # поэтому сравниваем названия в Python.
        ids = [d.pk for d in dishes if query.casefold() in d.name.casefold()]
        dishes = dishes.filter(pk__in=ids)

    sort = request.GET.get("sort", "")
    if sort in SORT_OPTIONS:
        dishes = dishes.order_by(SORT_OPTIONS[sort], "name")

    context = {
        "category": category,
        "categories": Category.objects.all(),
        "dishes": dishes,
        "query": query,
        "sort": sort,
    }
    return render(request, "menu/dish_list.html", context)


def dish_detail(request, dish_id):
    dish = get_object_or_404(Dish, pk=dish_id, is_available=True)
    context = {
        "dish": dish,
        "category": dish.category,
        "categories": Category.objects.all(),
        "form": CartAddForm(),
    }
    return render(request, "menu/dish_detail.html", context)
