import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.checkout

PAYMENT_SUCCESS = "Thanks for your purchase. Please check your email for payment."


@pytest.mark.smoke
def test_full_payment_form_submission(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Mocha")
    menu_page.open_payment()

    expect(menu_page.payment_modal.root.find()).to_be_visible()
    menu_page.payment_modal.fill("John Doe", "john.doe@example.com", promotion=True)
    expect(menu_page.payment_modal.name_input_field.find()).to_have_value("John Doe")
    expect(menu_page.payment_modal.email_input_field.find()).to_have_value(
        "john.doe@example.com"
    )
    expect(menu_page.payment_modal.promotion_checkbox.find()).to_be_checked()
    menu_page.payment_modal.submit()

    expect(menu_page.snackbar.find()).to_have_text(PAYMENT_SUCCESS)
    expect(menu_page.payment_modal.root.find()).to_be_hidden()
    expect(menu_page.header.cart_link.find()).to_have_text("cart (0)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $0.00")


def test_payment_form_requires_name_and_email(menu_page):
    menu_page.open()
    menu_page.open_payment()
    menu_page.payment_modal.submit()

    # Нативная HTML5-валидация не даёт отправить пустую форму
    expect(menu_page.payment_modal.root.find()).to_be_visible()
    assert menu_page.payment_modal.name_input_field.find().evaluate(
        "el => el.validity.valueMissing"
    ) is True
    assert menu_page.payment_modal.email_input_field.find().evaluate(
        "el => el.validity.valueMissing"
    ) is True
    expect(menu_page.snackbar.find()).to_be_hidden()


def test_payment_modal_can_be_closed(menu_page):
    menu_page.open()
    menu_page.open_payment()
    menu_page.payment_modal.close()
    expect(menu_page.payment_modal.root.find()).to_be_hidden()
