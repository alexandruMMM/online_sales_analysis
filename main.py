from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Gaming Laptop", 750.00, 3))
manager.add_product(Product("Wireless Mouse", 20.00, 50))
manager.add_product(Product("Keyboard", 45.00, 15))
manager.add_product(Product("Monitor", 180.00, 8))