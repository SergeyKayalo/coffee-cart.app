import allure
import pytest
from playwright.sync_api import expect
from tests.data import PRICES, PRODUCTS


# проверяем наличие надписи о пустой корзине
@allure.feature("Корзина")
@allure.story("Страница корзины")
@allure.title("Пустая корзина показывает сообщение и скрывает Total")
def test_cart_0_page(cart_page, attach_screenshot):
    cart_page.open()
    expect(cart_page.empty_message.find()).to_be_visible()
    expect(cart_page.total_btn.find()).to_have_count(0)
    attach_screenshot("Пустая корзина: сообщение и отсутствие Total")


# Убеждаемся в правильном подсчёте 2 одинаковых продуктов
@allure.feature("Корзина")
@allure.story("Страница корзины")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Корзина считает сумму двух одинаковых товаров")
def test_cart_page_2_mocha_total(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.add_product("Mocha")
    cart_page = menu_page.header.click_cart_link()
    mocha_price = PRICES["Mocha"]
    expect(cart_page.row_unit("Mocha").find()).to_have_text(
        f"${mocha_price:.2f} x 2"
    )
    expect(cart_page.row_total("Mocha").find()).to_have_text(
        f"${mocha_price * 2:.2f}"
    )
    expect(cart_page.total_btn.find()).to_have_text(
        f"Total: ${mocha_price * 2:.2f}"
    )


# Пробуем менять количество продуктов в корзине и убеждаемся в правильной сумме
@allure.feature("Корзина")
@allure.story("Страница корзины")
@allure.title("Кнопки + и − меняют количество и сумму")
@pytest.mark.parametrize("extra_clicks", [1, 19])
def test_buttons_update_totals(menu_page, extra_clicks):
    menu_page.open()
    menu_page.add_product("Americano")
    cart_page = menu_page.header.click_cart_link()

    for _ in range(extra_clicks):
        cart_page.increase("Americano")

    summ = 1 + extra_clicks
    americano_price = PRICES["Americano"]
    expect(cart_page.header.cart_link.find()).to_have_text(f"cart ({summ})")
    expect(cart_page.row_unit("Americano").find()).to_have_text(
        f"${americano_price:.2f} x {summ}"
    )
    expect(cart_page.total_btn.find()).to_have_text(
        f"Total: ${americano_price * summ:.2f}"
    )
    cart_page.decrease("Americano")
    expect(cart_page.row_unit("Americano").find()).to_have_text(
        f"${americano_price:.2f} x {summ - 1}"
    )


# Удаляем продукты из корзины и убеждаемся в появлении надписи о пустой корзине
@allure.feature("Корзина")
@allure.story("Страница корзины")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Удаление товара очищает корзину")
def test_remove_item_empties_cart(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    cart_page = menu_page.header.click_cart_link()
    cart_page.remove("Espresso")
    expect(cart_page.empty_message.find()).to_be_visible()
    expect(cart_page.header.cart_link.find()).to_have_text("cart (0)")


@allure.feature("Корзина")
@allure.story("Страница корзины")
@allure.title("Корзина с 7 разными товарами считает сумму")
def test_cart_with_seven_unique_products(menu_page):
    menu_page.open()
    seven_products = PRODUCTS[:7]
    for index, (name, _) in enumerate(seven_products, start=1):
        menu_page.add_product(name)
        if index in (3, 6):
            expect(menu_page.promo.find()).to_be_visible()
            menu_page.promo_click_no()
            expect(menu_page.promo.find()).to_be_hidden()

    expect(menu_page.header.cart_link.find()).to_have_text("cart (7)")
    cart_page = menu_page.header.click_cart_link()
    expect(cart_page.row_items.find()).to_have_count(7)
    expected_total = sum(price for _, price in seven_products)
    expect(cart_page.total_btn.find()).to_have_text(
        f"Total: ${expected_total:.2f}"
    )
