
class CartPage:

    def __init__(self, page):
        self.page = page

        # Product names in the cart
        self.cart_products = page.locator(".inventory_item_name")

        # Product quantities in the cart
        self.cart_quantities = page.locator(".cart_quantity")

    # Get all product names
    def get_product_names(self):
        return self.cart_products.all_inner_texts()

    # Get all product quantities
    def get_product_quantities(self):
        return self.cart_quantities.all_inner_texts()
