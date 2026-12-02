
from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@given("I am on the SauceDemo login page")
def step_open_login_page(context):
    context.login_page = LoginPage(context.page)
    context.login_page.open_login_page()


@when('I enter username "{username}" and password "{password}"')
def step_enter_credentials(context, username, password):
    context.login_page.enter_credentials(username, password)


@when("I click the login button")
def step_click_login(context):
    context.login_page.click_login()


@then("I should see the products page")
def step_verify_products_page(context):
    context.inventory_page = InventoryPage(context.page)
    assert context.inventory_page.is_products_page_displayed()


@then("I should see the login error message")
def step_verify_login_error(context):
    error_message = context.login_page.get_error_message()

    expected_message = (
        "Epic sadface: Username and password do not match "
        "any user in this service"
    )

    assert error_message == expected_message


@then("I should see the locked out error message")
def step_verify_locked_out_error(context):
    error_message = context.login_page.get_error_message()

    expected_message = "Epic sadface: Sorry, this user has been locked out."

    assert error_message == expected_message

@when("I add the Sauce Labs Backpack to the cart")
def step_add_product_to_cart(context):
    context.inventory_page.add_product_to_cart()


@then("I should see 1 item in the cart")
def step_verify_cart_count(context):
    cart_count = context.inventory_page.get_cart_count()
    assert cart_count == "1"

@when("I add multiple products to the cart")
def step_add_multiple_products(context):
    context.inventory_page.add_multiple_products_to_cart()


@when("I open the shopping cart")
def step_open_shopping_cart(context):
    context.inventory_page.open_cart()
    context.cart_page = CartPage(context.page)

@then("I should see all 3 products in the cart")
def step_verify_cart_products(context):
    product_names = context.cart_page.get_product_names()

    expected_products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

    assert product_names == expected_products

@then("each product should have quantity 1")
def step_verify_product_quantities(context):
    quantities = context.cart_page.get_product_quantities()

    assert quantities == ["1", "1", "1"]

@when("I click the checkout button")
def step_click_checkout(context):
    context.checkout_page = CheckoutPage(context.page)
    context.checkout_page.click_checkout()


@when("I enter customer information")
def step_enter_customer_information(context):
    context.checkout_page.enter_customer_information(
        "Susmita",
        "Rauta",
        "411001"
    )


@when("I click the continue button")
def step_click_continue(context):
    context.checkout_page.click_continue()


@then("I should see the checkout overview with 3 products")
def step_verify_checkout_overview(context):
    title = context.checkout_page.get_checkout_title()
    item_count = context.checkout_page.get_checkout_item_count()

    assert title == "Checkout: Overview"
    assert item_count == 3


@when("I finish the order")
def step_finish_order(context):
    context.checkout_page.click_finish()


@then("I should see the order confirmation message")
def step_verify_order_confirmation(context):
    message = context.checkout_page.get_confirmation_message()

    assert message == "Thank you for your order!"

@when("I sort products by price from low to high")
def step_sort_products_by_price(context):
    context.inventory_page.sort_by_price_low_to_high()


@then("products should be displayed in ascending price order")
def step_verify_price_sorting(context):
    prices = context.inventory_page.get_product_prices()

    price_values = [
        float(price.replace("$", ""))
        for price in prices
    ]

    assert price_values == sorted(price_values)

@when("I click the logout button")
def step_click_logout(context):
    context.inventory_page.logout()


@then("I should see the login page")
def step_verify_login_page(context):
    assert context.page.locator("#login-button").is_visible()
