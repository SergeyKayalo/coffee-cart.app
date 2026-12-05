import logging

from playwright.sync_api import Page

from elements.base_element import BaseElement
from elements.cart_preview_element import CartPreview
from elements.header_element import Header
from elements.payment_modal_element import PaymentModal

logger = logging.getLogger(__name__)


class BasePage:
    URL = None  # Заглушка, которую переопределим в дочерних классах

    def __init__(self, page: Page):
        self.page = page
        # Общие для всего сайта элементы подключаем сразу в базовом классе
        self.header = Header(self.page)
        self.cart_preview = CartPreview(self.page)
        self.payment_modal = PaymentModal(self.page)
        # Кнопка Total и снекбар есть на всех страницах
        self.total_btn = BaseElement(page, '[data-test="checkout"]')
        self.snackbar = BaseElement(page, ".snackbar")

    def open(self):
        if self.URL is None:
            raise ValueError(f"Укажите атрибут URL в классе {self.__class__.__name__}")
        self.page.goto(self.URL)

    # Общие действия с итоговой стоимостью
    def hover_total(self):
        logger.info("Навожу курсор на итоговую стоимость")
        self.total_btn.hover()

    def open_payment(self):
        logger.info("Открываю форму оплаты")
        self.total_btn.click()
