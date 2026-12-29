from menu.models import Dish

SESSION_KEY = "cart"
MAX_QUANTITY = 99


class Cart:
    """Корзина в сессии: {"id блюда": количество}.

    Ключи — строки, потому что сессия сохраняется в JSON.
    """

    def __init__(self, request):
        self.session = request.session
        self.items = self.session.get(SESSION_KEY, {})

    def add(self, dish, quantity=1):
        key = str(dish.pk)
        self.items[key] = min(self.items.get(key, 0) + quantity, MAX_QUANTITY)
        self.save()

    def decrease(self, dish):
        key = str(dish.pk)
        if key not in self.items:
            return
        self.items[key] -= 1
        if self.items[key] <= 0:
            del self.items[key]
        self.save()

    def remove(self, dish):
        if self.items.pop(str(dish.pk), None) is not None:
            self.save()

    def clear(self):
        self.items = {}
        self.save()

    def save(self):
        self.session[SESSION_KEY] = self.items

    def __iter__(self):
        """Позиции корзины с объектами блюд и суммами.

        Удалённые и недоступные блюда пропускаются.
        """
        dishes = Dish.objects.filter(pk__in=self.items.keys(), is_available=True)
        for dish in dishes:
            quantity = self.items[str(dish.pk)]
            yield {
                "dish": dish,
                "price": dish.price,
                "quantity": quantity,
                "cost": dish.price * quantity,
            }

    def __len__(self):
        """Общее количество порций в корзине."""
        return sum(item["quantity"] for item in self)

    def get_total(self):
        return sum(item["cost"] for item in self)
