from playwright.sync_api import Page


class InventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator("[data-test='title']")
        self.add_backpack_btn = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.remove_backpack_btn = page.locator("[data-test='remove-sauce-labs-backpack']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")

    def open(self):
        self.page.goto(self.URL)

    def add_backpack(self):
        self.add_backpack_btn.click()

    def remove_backpack(self):
        self.remove_backpack_btn.click()

    def go_to_cart(self):
        self.cart_link.click()