from django.urls import path

from . import views

app_name = "menu"

urlpatterns = [
    path("", views.dish_list, name="list"),
    path("category/<int:category_id>/", views.dish_list, name="category"),
    path("dish/<int:dish_id>/", views.dish_detail, name="dish"),
]
