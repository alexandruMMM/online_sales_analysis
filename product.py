class Product:
    """A product from the online store."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Print the product details."""
        print(f"{self.name}: price {self.price:.2f}, quantity {self.quantity}")

    def update_quantity(self, new_quantity):
        """Set a new quantity; negative values are not allowed."""
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = new_quantity