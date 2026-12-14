from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 750.00, 5))
manager.add_product(Product("Mouse", 20.00, 30))
manager.add_product(Product("Keyboard", 45.00, 15))
manager.add_product(Product("Monitor", 180.00, 8))

manager.display_products()
manager.display_total_value()