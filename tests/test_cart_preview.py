import allure
from playwright.sync_api import expect
from tests.data import PRICES


@allure.feature("Корзина")
@allure.story("Превью корзины")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("При наведении на Total открывается превью корзины")
def test_hover_total_shows_added_products(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.hover_total()
    expect(menu_page.cart_preview.root.find()).to_be_visible()
    expect(menu_page.cart_preview.item("Mocha").find()).to_contain_text("x 1")


@allure.feature("Корзина")
@allure.story("Превью корзины")
@allure.title("Кнопки + и − в превью меняют количество")
def test_preview_plus_and_minus_change_quantity(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.hover_total()
    mocha_price = PRICES["Mocha"]

    menu_page.cart_preview.increase("Mocha")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (2)")
    expect(menu_page.total_btn.find()).to_have_text(
        f"Total: ${mocha_price * 2:.2f}"
    )
    expect(menu_page.cart_preview.item("Mocha").find()).to_contain_text("x 2")

    menu_page.cart_preview.decrease("Mocha")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
    expect(menu_page.total_btn.find()).to_have_text(
        f"Total: ${mocha_price:.2f}"
    )


@allure.feature("Корзина")
@allure.story("Превью корзины")
@allure.title("Превью скрыто, когда корзина пуста")
def test_preview_is_hidden_when_cart_empty(menu_page, attach_screenshot):
    menu_page.open()
    menu_page.hover_total()
    expect(menu_page.cart_preview.root.find()).to_be_hidden()
    attach_screenshot("Превью корзины скрыто при пустой корзине")
