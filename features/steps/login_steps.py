
from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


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