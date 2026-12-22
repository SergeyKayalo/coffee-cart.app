import logging
import allure
from playwright.sync_api import expect

logger = logging.getLogger(__name__)


@allure.feature("Демо-режимы")
@allure.story("Реклама (ad=1)")
@allure.title("Параметр ad=1 показывает баннер и загружает меню")
def test_ad_param_shows_banner_and_menu(menu_page):
    menu_page.open("ad=1")

    expect(menu_page.ad_banner.find()).to_be_visible(timeout=7000)
    expect(menu_page.product_cards.find()).to_have_count(9)


@allure.feature("Демо-режимы")
@allure.story("Breakable (ошибка в консоли)")
@allure.title("В режиме breakable добавление товара пишет ошибку в консоль")
def test_breakable_mode_logs_console_error(menu_page):
    errors = []

    def on_console(msg):
        if msg.type == "error":
            errors.append(msg.text)
            logger.error("Ошибка в консоли браузера: %s", msg.text)

    menu_page.page.on("console", on_console)
    menu_page.open("breakable=1")
    menu_page.add_product("Espresso")

    expect(menu_page.header.cart_link.find()).to_have_text("cart (1)")
    assert "Some additional workflow is broken." in errors
    allure.attach(
        "\n".join(errors),
        name="Ошибки консоли браузера",
        attachment_type=allure.attachment_type.TEXT,
    )
