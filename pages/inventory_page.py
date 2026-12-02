
class InventoryPage:

    def __init__(self, page):
        self.page = page

        # Products page title
        self.page_title = page.locator(".title")

        # Sauce Labs Backpack Add to cart button
        self.add_to_cart_button = page.locator(
            "#add-to-cart-sauce-labs-backpack"
        )

        # Bike Light Add to cart button
        self.add_bike_light_button = page.locator(
            "#add-to-cart-sauce-labs-bike-light"
        )

        # Bolt T-Shirt Add to cart button
        self.add_bolt_tshirt_button = page.locator(
            "#add-to-cart-sauce-labs-bolt-t-shirt"
        )

        # Shopping cart badge
        self.cart_badge = page.locator(".shopping_cart_badge")

        # Shopping cart icon
        self.cart_link = page.locator(".shopping_cart_link")

        # Product sorting dropdown
        self.sort_dropdown = page.locator(".product_sort_container")

        # Product prices
        self.product_prices = page.locator(".inventory_item_price")

        # Menu button
        self.menu_button = page.locator("#react-burger-menu-btn")

        # Logout link
        self.logout_link = page.locator("#logout_sidebar_link")

    def is_products_page_displayed(self):
        return self.page_title.inner_text() == "Products"

    # Add one product to cart
    def add_product_to_cart(self):
        self.add_to_cart_button.click()

    # Add multiple products to cart
    def add_multiple_products_to_cart(self):
        self.add_product_to_cart()
        self.add_bike_light_button.click()
        self.add_bolt_tshirt_button.click()

    # Get cart item count
    def get_cart_count(self):
        return self.cart_badge.inner_text()

    # Open shopping cart
    def open_cart(self):
        self.cart_link.click()

    # Sort products by price: low to high
    def sort_by_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    # Get product prices
    def get_product_prices(self):
        return self.product_prices.all_inner_texts()

    # Logout from the application
    def logout(self):
        self.menu_button.click()
        self.logout_link.click()