import logging

import allure
from playwright.sync_api import Page

from elements.base_element import BaseElement
from pages.BasePage import BasePage

logger = logging.getLogger(__name__)


class MenuPage(BasePage):
    URL = "https://coffee-cart.app/"

    def __init__(self, page: Page):
        super().__init__(page)
        # Инициализация элементов
        self.product_cards = BaseElement(page, "li:has(.cup-body)")
        self.promo = BaseElement(page, ".promo")
        self.ad_banner = BaseElement(
            page, 'img[alt="free 1 bag of coffe beans advertisement"]'
        )
        self.add_to_cart_dialog = BaseElement(
            page, 'dialog[data-cy="add-to-cart-modal"]'
        )

    # Методы действий (шаги пользователя)
    def product_card(self, name: str):
        return BaseElement(self.page, f'li:has(.cup-body[aria-label="{name}"])')

    @allure.step("Применить промо-предложение")
    def promo_click_yes(self):
        BaseElement(self.page, '.yes').click()

    @allure.step("Отклонить промо-предложение")
    def promo_click_no(self):
        BaseElement(self.page, 'button:has-text("Nah, I\'ll skip.")').click()

    @allure.step("Добавить товар в корзину: {name}")
    def add_product(self, name: str):
        logger.info("Добавляю в корзину: %s", name)
        BaseElement(self.page, f'.cup-body[aria-label="{name}"]').click()

    @allure.step("Двойной клик по названию: {name}")
    def name_doubleclick(self, name: str):
        title = self.product_card(name).find().locator("h4")
        logger.info("Имя продукта до двойного клика': %s", title.inner_text())
        title.dblclick()
        logger.info("Имя продукта после двойного клика': %s", title.inner_text())

    @allure.step("Правый клик по товару: {name}")
    def name_right_click(self, name: str):
        BaseElement(self.page, f'.cup-body[aria-label="{name}"]').right_click()
        logger.info("Вызываем контекстное окно для добавления: %s", name)

    @allure.step("Подтвердить добавление в диалоге")
    def confirm_add_dialog(self):
        self.add_to_cart_dialog.find().get_by_role("button", name="Yes").click()

    @allure.step("Отклонить добавление в диалоге")
    def decline_add_dialog(self):
        self.add_to_cart_dialog.find().get_by_role("button", name="No").click()