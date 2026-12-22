# Финальный проект: UI-автотесты для coffee-cart.app
Небольшой интернет-магазин кофе: меню, корзина, всплывающее превью корзины,
страница корзины и оформление заказа.
Проект сделан по структуре из уроков "Page Object Model"

# Установка зависимоcтей
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest

# Параметры запуска:
## запустить все тесты и очистить старые результаты
pytest -o addopts="--alluredir=allure-results" --clean-alluredir

## запустить сервер и смотреть свежие результаты в браузере
allure serve allure-results --open

## сервер на фиксированном порту (без открытия браузера)
allure serve allure-results --port 5055

## Кастомные запуски (Allure-фильтры)

pytest --allure-stories "Превью корзины"     # изменилось hover-превью

pytest --allure-stories "Промо"              # изменилось промо

pytest --allure-stories "Карточки товаров"   # изменились карточки меню

pytest --allure-stories "Диалог добавления"  # изменился диалог по правому клику

pytest --allure-stories "Навигация"          # изменилась шапка/переходы

pytest --allure-stories "Страница корзины"   # изменилась таблица корзины

pytest --allure-stories "Форма оплаты"       # изменилась форма оплаты

pytest --allure-stories "Валидация формы"    # изменилась валидация

pytest --allure-features "Демо-режимы"       # ad=1 и breakable=1

pytest --allure-features "Меню"

pytest --allure-features "Корзина"

pytest --allure-features "Оформление заказа"

pytest --allure-features "Демо-режимы"

pytest --allure-severities critical

pytest --allure-features "Корзина" --allure-severities critical

# Что покрыто
| # | Элемент / сценарий | Тесты |
|---|---|---|
| 1 | Карточка товара: название и цена (9 товаров, параметризация) | `test_product_card_shows_name_and_price` |
| 2 | Смена языка названия по двойному клику | `test_product_name_doubleclick` |
| 3 | Добавление товара в корзину: счётчик `cart (n)` и сумма | `test_add_product_updates_counter_and_total`, `test_same_product_added_twice`, `test_total_sums_different_products` |
| 4 | Промо после трёх товаров: согласие и отказ | `test_promo_applied_when_3_products_added`, `test_promo_declined_keeps_total` |
| 5 | Hover-превью корзины: состав, количество, `+` / `-` | `test_cart_preview.py` (3 теста) |
| 6 | Страница корзины: unit-цена, сумма строки, `+` / `-`, удаление, 7 разных товаров | `test_cart.py` (6 проверок) |
| 7 | Форма «Payment details»: открытие из меню и корзины, полное заполнение, submit, результат, закрытие | `test_checkout.py` (14 проверок) |
| 8 | Диалог добавления по правому клику: Yes добавляет, No - нет | `test_right_click_opens_add_to_cart_dialog`, `test_right_click_decline_does_not_add_product` |
| 9 | Навигация: ссылка `menu` возвращает в меню, корзина сохраняется | `test_menu_link_returns_to_menu` |
| 10 | Демо-режимы: `?ad=1` показывает баннер, `?breakable=1` пишет ошибку в консоль и Allure-лог | `test_demo_modes.py` (2 теста) |

