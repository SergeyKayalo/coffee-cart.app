import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.cart


def test_empty_cart_page(cart_page):
    cart_page.open()
    expect(cart_page.empty_message.find()).to_be_visible()
    expect(cart_page.total_btn.find()).to_have_count(0)


@pytest.mark.smoke
def test_cart_page_shows_unit_and_row_total(menu_page):
    menu_page.open()
    menu_page.add_product("Mocha")
    menu_page.add_product("Mocha")
    cart_page = menu_page.header.click_cart_link()
    expect(cart_page.row_unit("Mocha").find()).to_have_text("$8.00 x 2")
    expect(cart_page.row_total("Mocha").find()).to_have_text("$16.00")
    expect(cart_page.total_btn.find()).to_have_text("Total: $16.00")


@pytest.mark.parametrize("extra_clicks", [1, 3])
def test_quantity_buttons_update_totals(menu_page, extra_clicks):
    menu_page.open()
    menu_page.add_product("Americano")
    cart_page = menu_page.header.click_cart_link()

    for _ in range(extra_clicks):
        cart_page.increase("Americano")

    quantity = 1 + extra_clicks
    expect(cart_page.header.cart_link.find()).to_have_text(f"cart ({quantity})")
    expect(cart_page.row_unit("Americano").find()).to_have_text(f"$7.00 x {quantity}")
    expect(cart_page.total_btn.find()).to_have_text(f"Total: ${7 * quantity:.2f}")

    cart_page.decrease("Americano")
    expect(cart_page.row_unit("Americano").find()).to_have_text(f"$7.00 x {quantity - 1}")


@pytest.mark.smoke
def test_remove_item_empties_cart(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    cart_page = menu_page.header.click_cart_link()
    cart_page.remove("Espresso")
    expect(cart_page.empty_message.find()).to_be_visible()
    expect(cart_page.header.cart_link.find()).to_have_text("cart (0)")
