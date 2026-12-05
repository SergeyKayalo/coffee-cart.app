import pytest
from playwright.sync_api import expect

PRODUCTS = [
    ("Espresso", "$10.00"),
    ("Espresso Macchiato", "$12.00"),
    ("Cappuccino", "$19.00"),
    ("Mocha", "$8.00"),
    ("Flat White", "$18.00"),
    ("Americano", "$7.00"),
    ("Cafe Latte", "$16.00"),
    ("Espresso Con Panna", "$14.00"),
    ("Cafe Breve", "$15.00"),
]

pytestmark = pytest.mark.menu


def test_menu_shows_all_products(menu_page):
    menu_page.open()
    expect(menu_page.product_cards.find()).to_have_count(len(PRODUCTS))


@pytest.mark.parametrize(
    ("name", "price"), PRODUCTS, ids=[name for name, _ in PRODUCTS]
)
def test_product_card_shows_name_and_price(menu_page, name, price):
    menu_page.open()
    card = menu_page.product_card(name)
    expect(card.find().locator("h4")).to_contain_text(name)
    expect(card.find().locator("small")).to_have_text(price)


@pytest.mark.smoke
@pytest.mark.parametrize(
    ("name", "price"), PRODUCTS[:3], ids=[name for name, _ in PRODUCTS[:3]]
)
def test_add_product_updates_counter_and_total(menu_page, name, price):
    menu_page.open()
    menu_page.add_product(name)
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
    expect(menu_page.total_btn.find()).to_have_text(f"Total: {price}")


def test_same_product_added_twice(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Espresso")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (2)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $20.00")


@pytest.mark.smoke
def test_total_sums_different_products(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Mocha")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (2)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $18.00")
