class ProductManager:
    """Manage the list of available products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a product to the list."""
        self.products.append(product)

    def display_products(self):
        """Print all available products."""
        print("Available products:")
        for product in self.products:
            product.display_info()

    def display_total_value(self):
        """Print the total value of the inventory."""
        total = sum(product.price * product.quantity for product in self.products)
        print(f"Total inventory value: {total:.2f}")