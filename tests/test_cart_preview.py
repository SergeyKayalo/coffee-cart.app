import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.cart


@pytest.mark.smoke
def test_hover_total_shows_added_products(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.hover_total()
    expect(menu_page.cart_preview.root.find()).to_be_visible()
    expect(menu_page.cart_preview.item("Mocha").find()).to_contain_text("x 1")


def test_preview_plus_and_minus_change_quantity(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.hover_total()

    menu_page.cart_preview.increase("Mocha")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (2)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $16.00")
    expect(menu_page.cart_preview.item("Mocha").find()).to_contain_text("x 2")

    menu_page.cart_preview.decrease("Mocha")
    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $8.00")


def test_preview_is_hidden_when_cart_empty(menu_page):
    menu_page.open()
    menu_page.hover_total()
    expect(menu_page.cart_preview.root.find()).to_be_hidden()
