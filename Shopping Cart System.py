
class Product:
    def __init__(self):
        self.product_id = int(input("Product ID: "))
        self.product_name = input("Product Name: ")
        self.price = int(input("Price: "))

    def display_product(self):
        print("Product ID:", self.product_id)
        print("Product Name:", self.product_name)
        print("Price:", self.price)


class ShoppingCart:
    def __init__(self):
        self.cart_items = []

    def add_item(self, product):
        self.cart_items.append(product)
        print("Product added to cart!")

    def remove_item(self, product_id):
        for product in self.cart_items:
            if product.product_id == product_id:
                self.cart_items.remove(product)
                print("Product removed!")
                return

        print("Product not found!")

    def view_cart(self):
        if not self.cart_items:
            print("Cart is empty!")
            return

        print("\n--- Shopping Cart ---")
        for product in self.cart_items:
            product.display_product()

    def calculate_total(self):
        total = 0

        for product in self.cart_items:
            total = total + product.price

        print("Total Bill:", total)


# Create Shopping Cart
cart = ShoppingCart()

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. View Cart")
    print("4. Calculate Total")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        d = Product()
        cart.add_item(d)

    elif choice == "2":
        product_id = int(input("Enter Product ID to remove: "))
        cart.remove_item(product_id)

    elif choice == "3":
        cart.view_cart()

    elif choice == "4":
        cart.calculate_total()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
