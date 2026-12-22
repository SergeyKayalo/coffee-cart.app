import logging

import allure
from playwright.sync_api import Page

from elements.base_element import BaseElement

logger = logging.getLogger(__name__)


class PaymentModal:
    def __init__(self, page: Page):
        self.page = page
        self.root = BaseElement(page, ".modal")  # Модальное окно оплаты
        self.name_input_field = BaseElement(page, "#name")
        self.email_input_field = BaseElement(page, "#email")
        self.promotion_checkbox = BaseElement(page, "#promotion")
        self.submit_btn = BaseElement(page, "#submit-payment")
        self.close_btn = BaseElement(page, ".modal .close")

    # Методы элемента
    @allure.step("Заполнить форму оплаты: {name} <{email}>")
    def fill(self, name: str, email: str, promotion: bool = False):
        logger.info("Заполняю форму оплаты: %s <%s>", name, email)
        self.name_input_field.fill(name)
        self.email_input_field.fill(email)
        if promotion:
            self.promotion_checkbox.check()

    @allure.step("Отправить форму оплаты")
    def submit(self):
        logger.info("Отправляю форму оплаты")
        self.submit_btn.click()

    @allure.step("Закрыть форму оплаты")
    def close(self):
        logger.info("Закрываю форму оплаты")
        self.close_btn.click()
