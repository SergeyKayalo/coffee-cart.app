import logging

from playwright.sync_api import Page

from elements.base_element import BaseElement
from pages.BasePage import BasePage

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    URL = "https://coffee-cart.app/cart"

    def __init__(self, page: Page):
        super().__init__(page)
        # Инициализация элементов
        self.empty_message = BaseElement(page, "text=No coffee, go add some.")
        # Превью корзины содержит такие же .list-item, поэтому берём только строки таблицы

    @staticmethod
    def _row_selector(name: str) -> str:
        return f'ul:not(.cart-preview) > li.list-item:has(div:text-is("{name}"))'

    # Методы действий (шаги пользователя)
    def row(self, name: str):
        return BaseElement(self.page, self._row_selector(name))

    def row_unit(self, name: str):
        return BaseElement(self.page, f'{self._row_selector(name)} .unit-desc')

    def row_total(self, name: str):
        return BaseElement(self.page, f'{self._row_selector(name)} > div:nth-child(3)')

    def increase(self, name: str):
        logger.info("Корзина: +1 %s", name)
        BaseElement(
            self.page,
            self._row_selector(name) + f' button[aria-label="Add one {name}"]',
        ).click()

    def decrease(self, name: str):
        logger.info("Корзина: -1 %s", name)
        BaseElement(
            self.page,
            self._row_selector(name) + f' button[aria-label="Remove one {name}"]',
        ).click()

    def remove(self, name: str):
        logger.info("Корзина: удаляю %s", name)
        BaseElement(
            self.page,
            self._row_selector(name) + f' button[aria-label="Remove all {name}"]',
        ).click()
