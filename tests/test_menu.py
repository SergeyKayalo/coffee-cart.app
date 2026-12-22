import random
import allure
import pytest
from playwright.sync_api import expect
from tests.data import PRICES, PRODUCTS, PROMO_PRICE


@allure.feature("Меню")
@allure.story("Карточки товаров")
@allure.title("В меню отображаются все товары")
def test_menu_shows_all_products(menu_page):
    menu_page.open()
    expect(menu_page.product_cards.find()).to_have_count(len(PRODUCTS))


@allure.feature("Меню")
@allure.story("Карточки товаров")
@allure.title("Карточка товара показывает название и цену")
@pytest.mark.parametrize(
    ("name", "price"), PRODUCTS, ids=[name for name, price in PRODUCTS]
)
def test_product_card_shows_name_and_price(menu_page, name, price):
    menu_page.open()
    card = menu_page.product_card(name)
    expect(card.find().locator("h4")).to_contain_text(name)
    expect(card.find().locator("small")).to_have_text(f"${price:.2f}")


@allure.feature("Меню")
@allure.story("Карточки товаров")
@allure.title("Двойной клик по названию меняет язык на китайский")
@pytest.mark.parametrize(("name", "name_ch"), [("Mocha", "摩卡")])
def test_product_name_doubleclick(menu_page, name, name_ch):
    menu_page.open()
    title = menu_page.product_card(name).find().locator("h4")

    expect(title).to_contain_text(name)
    menu_page.name_doubleclick(name)
    expect(title).to_contain_text(name_ch)

    menu_page.name_doubleclick(name)
    expect(title).to_contain_text(name)


@allure.feature("Меню")
@allure.story("Добавление в корзину")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Добавление товара обновляет счётчик и сумму")
@pytest.mark.parametrize(
    ("name", "price"), PRODUCTS[:3], ids=[name for name, _ in PRODUCTS[:3]]
)
def test_add_product_updates_counter_and_total(menu_page, name, price):
    menu_page.open()
    menu_page.add_product(name)
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
    expect(menu_page.total_btn.find()).to_have_text(f"Total: ${price:.2f}")


@allure.feature("Меню")
@allure.story("Добавление в корзину")
@allure.title("Повторное добавление товара увеличивает количество")
def test_same_product_added_twice(menu_page):
    menu_page.open()
    product_count = 2
    for _ in range(product_count):
        menu_page.add_product("Espresso")
    expect(menu_page.header.cart_link.find()).to_have_text(f"cart ({product_count})")
    expect(menu_page.total_btn.find()).to_have_text(f"Total: ${PRODUCTS[0][1]*product_count:.2f}")


@allure.feature("Меню")
@allure.story("Промо")
@allure.title("После трёх товаров применяется промо-предложение")
def test_promo_applied_when_3_products_added(menu_page):
    menu_page.open()
    product_count = 3
    total_coast = 0
    for _ in range(product_count):
        product_name, product_coast = random.choice(PRODUCTS)
        menu_page.add_product(product_name)
        total_coast += product_coast
    expect(menu_page.header.cart_link.find()).to_have_text(f"cart ({product_count})")
    expect(menu_page.promo.find()).to_be_visible()
    menu_page.promo_click_yes()
    expect(menu_page.total_btn.find()).to_have_text(
        f"Total: ${total_coast+PROMO_PRICE:.2f}"
    )


@allure.feature("Меню")
@allure.story("Добавление в корзину")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Итоговая сумма складывается из разных товаров")
def test_total_sums_different_products(menu_page):
    menu_page.open()
    product_count = 2
    total_coast = 0
    for _ in range(product_count):
        product_name, product_coast = random.choice(PRODUCTS)
        menu_page.add_product(product_name)
        total_coast += product_coast
    expect(menu_page.header.cart_link.find()).to_have_text(f"cart ({product_count})")
    expect(menu_page.total_btn.find()).to_have_text(f"Total: ${total_coast:.2f}")


@allure.feature("Меню")
@allure.story("Диалог добавления")
@allure.title("Правый клик по товару открывает диалог добавления")
def test_right_click_opens_add_to_cart_dialog(menu_page):
    menu_page.open()
    menu_page.name_right_click("Mocha")

    expect(menu_page.add_to_cart_dialog.find()).to_be_visible()
    expect(menu_page.add_to_cart_dialog.find()).to_contain_text(
        "Add Mocha to the cart?"
    )
    menu_page.confirm_add_dialog()
    expect(menu_page.add_to_cart_dialog.find()).to_be_hidden()
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")


@allure.feature("Меню")
@allure.story("Диалог добавления")
@allure.title("Отказ в диалоге добавления не добавляет товар")
def test_right_click_decline_does_not_add_product(menu_page):
    menu_page.open()
    menu_page.name_right_click("Mocha")

    expect(menu_page.add_to_cart_dialog.find()).to_be_visible()
    menu_page.decline_add_dialog()
    expect(menu_page.add_to_cart_dialog.find()).to_be_hidden()
    expect(menu_page.header.cart_link.find()).to_have_text("cart (0)")


@allure.feature("Меню")
@allure.story("Промо")
@allure.title("Отказ от промо не меняет сумму")
def test_promo_declined_keeps_total(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Espresso")
    menu_page.add_product("Espresso")

    expect(menu_page.promo.find()).to_be_visible()
    menu_page.promo_click_no()
    expect(menu_page.promo.find()).to_be_hidden()
    expect(menu_page.header.cart_link.find()).to_have_text("cart (3)")
    expect(menu_page.total_btn.find()).to_have_text(
        f"Total: ${PRICES['Espresso'] * 3:.2f}"
    )


@allure.feature("Меню")
@allure.story("Навигация")
@allure.title("Ссылка menu возвращает в меню и сохраняет корзину")
def test_menu_link_returns_to_menu(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    cart_page = menu_page.header.click_cart_link()
    menu_page = cart_page.header.click_menu_link()

    expect(menu_page.product_cards.find()).to_have_count(9)
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
