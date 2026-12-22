import logging

import allure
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
        self.row_items = BaseElement(page, "ul:not(.cart-preview) > li.list-item")

    # Методы действий (шаги пользователя)
    def _row(self, name: str):
        return BaseElement(
            self.page,
            f'ul:not(.cart-preview) > li.list-item:has(div:text-is("{name}"))',
        )

    def row_unit(self, name: str):
        return BaseElement(self.page, f'{self._row(name).locator} .unit-desc')

    def row_total(self, name: str):
        return BaseElement(self.page, f'{self._row(name).locator} > div:nth-child(3)')

    @allure.step("Увеличить количество: {name}")
    def increase(self, name: str):
        logger.info("Корзина: +1 %s", name)
        BaseElement(
            self.page,
            f'{self._row(name).locator} button[aria-label="Add one {name}"]',
        ).click()

    @allure.step("Уменьшить количество: {name}")
    def decrease(self, name: str):
        logger.info("Корзина: -1 %s", name)
        BaseElement(
            self.page,
            f'{self._row(name).locator} button[aria-label="Remove one {name}"]',
        ).click()

    @allure.step("Удалить товар из корзины: {name}")
    def remove(self, name: str):
        logger.info("Корзина: удаляю %s", name)
        BaseElement(
            self.page,
            f'{self._row(name).locator} button[aria-label="Remove all {name}"]',
        ).click()
