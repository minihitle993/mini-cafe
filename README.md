# Мини-кафе

Учебный сайт кафе на Django: меню по категориям, корзина в сессии и оформление заказа.

Приложения:

- `menu` — категории и блюда
- `cart` — корзина посетителя (хранится в сессии)
- `orders` — оформление и хранение заказов

Дополнительно: скрытие недоступных блюд, поиск, сортировка по цене,
уменьшение количества в корзине, фото блюд.

## Запуск

Windows (PowerShell или cmd):

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

macOS / Linux:

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Сайт: http://127.0.0.1:8000/
Админка: http://127.0.0.1:8000/admin/

Категории и блюда добавляются через админку.
