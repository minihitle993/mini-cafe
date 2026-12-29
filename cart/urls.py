from django.urls import path

from . import views

app_name = "cart"

urlpatterns = [
    path("", views.cart_detail, name="detail"),
    path("add/<int:dish_id>/", views.cart_add, name="add"),
    path("decrease/<int:dish_id>/", views.cart_decrease, name="decrease"),
    path("remove/<int:dish_id>/", views.cart_remove, name="remove"),
]
