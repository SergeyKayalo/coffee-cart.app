from playwright.sync_api import Page


class BaseElement:
    def __init__(self, page: Page, locator: str):
        self.page = page
        self.locator = locator

    def find(self):
        return self.page.locator(self.locator)

    def click(self):
        self.find().click()

    def right_click(self):
        self.find().click(button="right")

    def double_click(self):
        self.find().dblclick()

    def hover(self):
        self.find().hover()

    def fill(self, value: str):
        self.find().fill(value)

    def check(self):
        self.find().check()
