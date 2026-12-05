import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.menu_page import MenuPage


@pytest.fixture
def menu_page(page: Page):
    return MenuPage(page)


@pytest.fixture
def cart_page(page: Page):
    return CartPage(page)
