from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_valid_user_login(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(InventoryPage.URL)
    expect(inventory_page.title).to_have_text("Products")


def test_locked_out_user_login_negative(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("Sorry, this user has been locked out.")


def test_add_and_remove_cart_item(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page.add_backpack()
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.remove_backpack()
    expect(inventory_page.cart_badge).not_to_be_visible()


def test_unauthenticated_inventory_redirect_negative(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    inventory_page.open()

    expect(page).to_have_url(LoginPage.URL)
    expect(login_page.error_message).to_contain_text("when you are logged in")


def test_end_to_end_checkout(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page.add_backpack()
    inventory_page.go_to_cart()

    expect(cart_page.item_name).to_have_text("Sauce Labs Backpack")
    cart_page.proceed_to_checkout()

    checkout_page.fill_customer_info("Sumeyye", "Beris", "34000")
    checkout_page.finish_order()

    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")