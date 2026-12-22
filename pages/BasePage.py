import logging

import allure
from playwright.sync_api import Page

from elements.base_element import BaseElement
from elements.cart_preview_element import CartPreview
from elements.header_element import Header
from elements.payment_modal_element import PaymentModal


logger = logging.getLogger(__name__)


class BasePage:
    URL = None

    def __init__(self, page: Page):
        self.page = page
        self.header = Header(self.page)
        self.cart_preview = CartPreview(self.page)
        self.payment_modal = PaymentModal(self.page)
        self.total_btn = BaseElement(page, '[data-test="checkout"]')
        self.snackbar = BaseElement(page, ".snackbar")

    @allure.step("Открыть страницу")
    def open(self, query: str = ""):
        if self.URL is None:
            raise ValueError(f"Укажите атрибут URL в классе {self.__class__.__name__}")
        url = f"{self.URL}?{query}" if query else self.URL
        logger.info("Открываю %s", url)
        self.page.goto(url)

    # Общие действия с итоговой стоимостью
    @allure.step("Навести курсор на итоговую сумму")
    def hover_total(self):
        logger.info("Навожу курсор на итоговую стоимость")
        self.total_btn.hover()

    @allure.step("Открыть форму оплаты")
    def open_payment(self):
        logger.info("Открываю форму оплаты")
        self.total_btn.click()
