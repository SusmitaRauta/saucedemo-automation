from playwright.sync_api import expect

class CheckoutPage:

    def __init__(self, page):
        self.page = page

        # Checkout button in cart
        self.checkout_button = page.locator("#checkout")

        # Customer information fields
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")

        # Continue button
        self.continue_button = page.locator("#continue")

        # Checkout overview
        self.checkout_title = page.locator(".title")
        self.checkout_items = page.locator(".cart_item")

        # Finish button
        self.finish_button = page.locator("#finish")

        # Order confirmation message
        self.confirmation_message = page.locator(".complete-header")

    # Click checkout button
    def click_checkout(self):
        self.checkout_button.click()

    # Enter customer information
    def enter_customer_information(self, first_name, last_name, postal_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    # Click continue
    def click_continue(self):
        self.continue_button.click()
        self.page.wait_for_url("**/checkout-step-two.html")

    # Get checkout page title
    def get_checkout_title(self):
        expect(self.checkout_title).to_have_text("Checkout: Overview")
        return self.checkout_title.inner_text()

    # Get number of products in checkout
    def get_checkout_item_count(self):
        return self.checkout_items.count()

    # Click finish button
    def click_finish(self):
        self.finish_button.click()

    # Get order confirmation message
    def get_confirmation_message(self):
        return self.confirmation_message.inner_text()
