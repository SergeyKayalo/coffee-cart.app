import allure
import pytest
from playwright.sync_api import expect

PAYMENT_SUCCESS = "Thanks for your purchase. Please check your email for payment."


@allure.feature("Оформление заказа")
@allure.story("Форма оплаты")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Полное заполнение формы оплаты и успешный заказ")
@pytest.mark.parametrize(
    ("user_name", "user_email", "promotion"),
    [
        ("Иван Иванов", "petrov@gmail.com", True),
        ("19", "petrov.qwe@gmail.ru", False),
        ("@#$%^&*()_+", "tyy-rrr@mail.ru", True),
        ("Ivan Petrov", "1234@gggg.ddd", False),
    ],
    ids=["valid", "short-name", "special-name", "latin-name"],
)
def test_full_payment_form_submission(menu_page, user_name, user_email, promotion):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Mocha")
    menu_page.open_payment()
    expect(menu_page.payment_modal.root.find()).to_be_visible()
    menu_page.payment_modal.fill(user_name, user_email, promotion=promotion)
    expect(menu_page.payment_modal.name_input_field.find()).to_have_value(user_name)
    expect(menu_page.payment_modal.email_input_field.find()).to_have_value(user_email)
    if promotion:
        expect(menu_page.payment_modal.promotion_checkbox.find()).to_be_checked()
    else:
        expect(menu_page.payment_modal.promotion_checkbox.find()).not_to_be_checked()
    menu_page.payment_modal.submit()

    expect(menu_page.snackbar.find()).to_have_text(PAYMENT_SUCCESS)
    expect(menu_page.payment_modal.root.find()).to_be_hidden()
    expect(menu_page.header.cart_link.find()).to_have_text("cart (0)")
    expect(menu_page.total_btn.find()).to_have_text("Total: $0.00")


@allure.feature("Оформление заказа")
@allure.story("Валидация формы")
@allure.title("Форма оплаты не отправляется с невалидным email")
@pytest.mark.parametrize(
    ("user_name", "user_email", "promotion"),
    [
        ("Иван Иванов", "petrov", True),
        ("Иван Иванов", "@", True),
        ("Иван Иванов", "@gmail", True),
        ("Иван Иванов", "petrov@@gmail.com", True),
        ("Иван Иванов", "petrov@gmail.", True),
        ("Иван Иванов", "петров@gmail.ком", True),
        ("Иван Иванов", "ivan petrov@yahoo.com", True),
    ],
    ids=[
        "not_valid_email__petrov",
        "not_valid_email__@",
        "not_valid_email__@gmail",
        "not_valid_email__petrov@@gmail.com",
        "not_valid_email__petrov@gmail.",
        "not_valid_email__петров@gmail.ком",
        "not_valid_email__ivan petrov@yahoo.com",
    ],
)
def test_no_payment_form_submission_not_valid_email(
    menu_page, user_name, user_email, promotion, attach_screenshot
):
    menu_page.open()
    menu_page.add_product("Espresso")
    menu_page.add_product("Mocha")
    menu_page.open_payment()
    expect(menu_page.payment_modal.root.find()).to_be_visible()
    menu_page.payment_modal.fill(user_name, user_email, promotion=promotion)
    expect(menu_page.payment_modal.name_input_field.find()).to_have_value(user_name)
    expect(menu_page.payment_modal.email_input_field.find()).to_have_value(user_email)
    if promotion:
        expect(menu_page.payment_modal.promotion_checkbox.find()).to_be_checked()
    else:
        expect(menu_page.payment_modal.promotion_checkbox.find()).not_to_be_checked()
    menu_page.payment_modal.submit()
    assert menu_page.payment_modal.email_input_field.find().evaluate(
        "el => el.validity.typeMismatch"
    ) is True
    attach_screenshot(f"Невалидный email: {user_email}")
    # expect(menu_page.snackbar.find()).to_be_hidden()


@allure.feature("Оформление заказа")
@allure.story("Валидация формы")
@allure.title("Форма оплаты требует имя и email")
def test_payment_form_requires_name_and_email(menu_page, attach_screenshot):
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
    attach_screenshot("Пустая форма: ошибки обязательных полей")


@allure.feature("Оформление заказа")
@allure.story("Форма оплаты")
@allure.title("Модальное окно оплаты закрывается")
def test_payment_modal_can_be_closed(menu_page):
    menu_page.open()
    menu_page.open_payment()
    menu_page.payment_modal.close()
    expect(menu_page.payment_modal.root.find()).to_be_hidden()


@allure.feature("Оформление заказа")
@allure.story("Форма оплаты")
@allure.title("Форма оплаты открывается из корзины")
def test_payment_modal_opens_from_cart(menu_page):
    menu_page.open()
    menu_page.add_product("Espresso")
    cart_page = menu_page.header.click_cart_link()
    cart_page.open_payment()

    expect(cart_page.payment_modal.root.find()).to_be_visible()
    expect(cart_page.payment_modal.root.find()).to_contain_text("Payment details")
    cart_page.payment_modal.close()
    expect(cart_page.payment_modal.root.find()).to_be_hidden()
