from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

p1 = Product("Gaming Laptop", 1500, 3)
p2 = Product("Wireless Mouse", 25, 40)
p3 = Product("Keyboard", 60, 20)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

cart = Cart()

cart.add_to_cart(p1)
cart.add_to_cart(p2)
cart.add_to_cart(p3)
cart.show_cart()
print("Total cart value:", cart.calculate_total())

