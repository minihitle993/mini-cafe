from django.core.validators import MinValueValidator
from django.db import models

from menu.models import Dish


class Order(models.Model):
    customer_name = models.CharField("Имя клиента", max_length=100)
    phone = models.CharField("Телефон", max_length=20)
    table_number = models.PositiveIntegerField(
        "Номер столика", validators=[MinValueValidator(1)]
    )
    comment = models.TextField("Комментарий", blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    is_done = models.BooleanField("Выполнен", default=False)

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Заказ №{self.pk} — {self.customer_name}"

    def get_total(self):
        return sum(item.get_cost() for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="items", verbose_name="Заказ"
    )
    # PROTECT: нельзя удалить блюдо, которое есть в заказах
    dish = models.ForeignKey(Dish, on_delete=models.PROTECT, verbose_name="Блюдо")
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField("Количество", default=1)

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"

    def __str__(self):
        return f"{self.dish} × {self.quantity}"

    def get_cost(self):
        # В админке у пустой строки цены ещё нет
        if self.price is None or self.quantity is None:
            return 0
        return self.price * self.quantity
