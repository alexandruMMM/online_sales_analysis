import random

from cart import Cart
from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Gaming Laptop", 750.00, 3))
manager.add_product(Product("Wireless Mouse", 20.00, 50))
manager.add_product(Product("Keyboard", 45.00, 15))
manager.add_product(Product("Monitor", 180.00, 8))

# Add 3 randomly selected products to the cart
cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_product(product)

cart.display_contents()
print(f"Total to pay: {cart.calculate_total():.2f}")
