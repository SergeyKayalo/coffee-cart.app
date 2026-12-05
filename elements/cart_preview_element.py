import logging

from playwright.sync_api import Page

from elements.base_element import BaseElement

logger = logging.getLogger(__name__)


class CartPreview:
    def __init__(self, page: Page):
        self.page = page
        self.root = BaseElement(page, ".cart-preview")  # Превью корзины при наведении на Total

    @staticmethod
    def _item_selector(name: str) -> str:
        return f'.cart-preview .list-item:has(span:text-is("{name}"))'

    def item(self, name: str):
        return BaseElement(self.page, self._item_selector(name))

    # Методы элемента
    def increase(self, name: str):
        logger.info("В превью корзины: +1 %s", name)
        BaseElement(
            self.page,
            self._item_selector(name) + f' button[aria-label="Add one {name}"]',
        ).click()

    def decrease(self, name: str):
        logger.info("В превью корзины: -1 %s", name)
        BaseElement(
            self.page,
            self._item_selector(name) + f' button[aria-label="Remove one {name}"]',
        ).click()
