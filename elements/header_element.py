from playwright.sync_api import Page

from elements.base_element import BaseElement


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = BaseElement(page, 'a[href="/cart"]')

    # Методы элемента
    def click_cart_link(self):
        from pages.cart_page import CartPage  # импорт тут чтоб не было замкнутого импорта

        self.cart_link.click()
        return CartPage(self.page)  # Переходим на страницу корзины в той же вкладке
