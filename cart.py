class Cart:
    """The customer's shopping cart."""

    def __init__(self):
        self.cart_items = []

    def add_product(self, product):
        """Add one unit of a product to the cart."""
        self.cart_items.append(product)

    def calculate_total(self):
        """Return the total amount to pay."""
        return sum(product.price for product in self.cart_items)

    def display_contents(self):
        """Print the products in the cart."""
        print("Cart contents:")
        for product in self.cart_items:
            print(f"- {product.name}: {product.price:.2f}")