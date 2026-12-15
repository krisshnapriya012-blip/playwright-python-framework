import json
import allure
from pathlib import Path

import pytest

# Load login test data from JSON file
data_file = Path(__file__).parent.parent / "test_data" / "login_data.json"

with open(data_file, "r") as file:
    login_data = json.load(file)

def get_valid_login_credentials():

    username = login_data["valid_login_data"]["username"]
    password = login_data["valid_login_data"]["password"]

    return username, password

from config.config import Config

from pages.login_page import LoginPage

from pages.inventory_page import InventoryPage

from pages.cart_page import CartPage

from pages.checkout_page import CheckoutPage

@allure.title("Verify successful login")
@allure.description("Verify that a valid user can log in and navigate to the inventory page.")
@allure.severity(allure.severity_level.CRITICAL)
def test_open_saucedemo(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    username = login_data["valid_login_data"]["username"]
    password = login_data["valid_login_data"]["password"]

    login_page.login(username, password)

    assert browser_page.url.endswith("inventory.html")

def test_get_product_names(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    username, password = get_valid_login_credentials()

    login_page.login(username, password)

    inventory_page = InventoryPage(browser_page)

    product_names = inventory_page.get_product_names()

    print("Products available:", product_names)

    assert len(product_names) > 0
    assert "Sauce Labs Backpack" in product_names

@pytest.mark.regression
def test_add_product_to_cart(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    username, password = get_valid_login_credentials()

    login_page.login(username, password)

    inventory_page = InventoryPage(browser_page)

    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    assert browser_page.locator(".shopping_cart_badge").inner_text() == "1"

def test_view_cart_products(browser_page):

    login_page = LoginPage(browser_page)
    login_page.navigate_to(Config.BASE_URL)
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(browser_page)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    cart_page = CartPage(browser_page)
    cart_page.open_cart()

    cart_products = cart_page.get_cart_product_names()

    print("Products in cart:", cart_products)

    assert "Sauce Labs Backpack" in cart_products

def test_remove_product_from_cart(browser_page):

    login_page = LoginPage(browser_page)
    login_page.navigate_to(Config.BASE_URL)
    username, password = get_valid_login_credentials()

    login_page.login(username, password)

    inventory_page = InventoryPage(browser_page)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    cart_page = CartPage(browser_page)
    cart_page.open_cart()

    cart_page.remove_product("Sauce Labs Backpack")

    cart_products = cart_page.get_cart_product_names()

    assert "Sauce Labs Backpack" not in cart_products

def test_complete_purchase(browser_page):

    login_page = LoginPage(browser_page)
    login_page.navigate_to(Config.BASE_URL)
    username, password = get_valid_login_credentials()

    login_page.login(username, password)

    inventory_page = InventoryPage(browser_page)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")

    cart_page = CartPage(browser_page)
    cart_page.open_cart()

    cart_page.click(cart_page.CHECKOUT_BUTTON)

    checkout_page = CheckoutPage(browser_page)

    checkout_page.enter_customer_information(
        "John",
        "Smith",
        "12345"
    )

    checkout_page.continue_checkout()

    checkout_page.finish_checkout()

    confirmation = checkout_page.get_confirmation_message()

    assert confirmation == "Thank you for your order!"

def test_login_with_invalid_password(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    username, password = get_valid_login_credentials()

    login_page.login(username, "wrong_password")

    error_message = login_page.get_error_message()

    assert error_message == (
        "Epic sadface: Username and password do not match any user in this service"
    )
    
def test_login_with_locked_out_user(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    login_page.login("locked_out_user", "secret_sauce")

    error_message = login_page.get_error_message()

    assert error_message == (
        "Epic sadface: Sorry, this user has been locked out."
    )

def test_login_with_invalid_username(browser_page):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    login_page.login("wrong_user", "secret_sauce")

    error_message = login_page.get_error_message()

    assert error_message == (
        "Epic sadface: Username and password do not match any user in this service"
    )

@pytest.mark.parametrize(
    "test_data",
    login_data["invalid_login_data"],
    ids=[
        data["test_case"]
        for data in login_data["invalid_login_data"]
    ]
)
def test_login_with_invalid_credentials(browser_page, test_data):

    login_page = LoginPage(browser_page)

    login_page.navigate_to(Config.BASE_URL)

    login_page.login(
        test_data["username"],
        test_data["password"]
    )

    error_message = login_page.get_error_message()

    assert error_message == (
        "Epic sadface: Username and password do not match any user in this service"
    )

