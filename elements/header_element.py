import allure
from playwright.sync_api import Page

from elements.base_element import BaseElement


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = BaseElement(page, 'a[href="/cart"]')
        self.menu_link = BaseElement(page, 'a[href="/"]')
        self.github_link = BaseElement(page, 'a[href="/github"]')

    # Методы элемента
    @allure.step("Перейти в корзину")
    def click_cart_link(self):
        from pages.cart_page import CartPage

        self.cart_link.click()
        return CartPage(self.page)

    @allure.step("Перейти в меню")
    def click_menu_link(self):
        from pages.menu_page import MenuPage

        self.menu_link.click()
        return MenuPage(self.page)