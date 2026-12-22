import logging

import allure
from playwright.sync_api import Page

from elements.base_element import BaseElement

logger = logging.getLogger(__name__)


class CartPreview:
    def __init__(self, page: Page):
        self.page = page
        self.root = BaseElement(page, ".cart-preview")  # Превью корзины при наведении на Total

    # Методы элемента
    def item(self, name: str):
        return BaseElement(
            self.page,
            f'.cart-preview .list-item:has(span:text-is("{name}"))',
        )

    @allure.step("В превью корзины: +1 {name}")
    def increase(self, name: str):
        logger.info("В превью корзины: +1 %s", name)
        BaseElement(
            self.page,
            f'{self.item(name).locator} button[aria-label="Add one {name}"]',
        ).click()

    @allure.step("В превью корзины: -1 {name}")
    def decrease(self, name: str):
        logger.info("В превью корзины: -1 %s", name)
        BaseElement(
            self.page,
            f'{self.item(name).locator} button[aria-label="Remove one {name}"]',
        ).click()
