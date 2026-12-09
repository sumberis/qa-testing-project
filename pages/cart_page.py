from playwright.sync_api import Page


class CartPage:
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.item_name = page.locator(".cart_item [data-test='inventory-item-name']")
        self.checkout_btn = page.locator("[data-test='checkout']")

    def proceed_to_checkout(self):
        self.checkout_btn.click()