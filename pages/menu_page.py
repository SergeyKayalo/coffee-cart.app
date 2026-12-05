import logging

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

    # Методы действий (шаги пользователя)
    def product_card(self, name: str):
        return BaseElement(self.page, f'li:has(.cup-body[aria-label="{name}"])')

    def add_product(self, name: str):
        logger.info("Добавляю в корзину: %s", name)
        BaseElement(self.page, f'.cup-body[aria-label="{name}"]').click()
