class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

class Store:
    def __init__(self):
        self.products = [
            Product("Laptop", 999.99, 10),
            Product("Smartphone", 499.99, 20),
            Product("Headphones", 199.99, 15),
            Product("Smartwatch", 299.99, 5),
            Product("Tablet", 399.99, 8)
        ]

    def add_product(self, product):
        self.products.append(product)

    def display_inventory(self):
        print("\n--- Store Inventory ---")
        for product in self.products:
            print(f"{product.name} - ${product.price} (Stock: {product.stock})")

    def find_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                return product
        return None

class ShoppingCart:
    def __init__(self):
        self.cart_items = {}  # {product_object: quantity}

    def add_to_cart(self, product, quantity):
        if product.stock >= quantity:
            if product in self.cart_items:
                self.cart_items[product] += quantity
            else:
                self.cart_items[product] = quantity

            product.stock -= quantity
            print(f"Added {quantity} {product.name}(s) to cart.")
        else:
            print(f"Not enough stock for {product.name}.")

    def remove_from_cart(self, product):
        if product in self.cart_items:
            quantity = self.cart_items[product]
            product.stock += quantity
            del self.cart_items[product]
            print(f"Removed {product.name} from cart.")
        else:
            print("Product not in cart.")

    def view_cart(self):
        print("\n--- Shopping Cart ---")
        if not self.cart_items:
            print("Cart is empty.")
            return

        for product, quantity in self.cart_items.items():
            print(f"{product.name} x{quantity} - ${product.price * quantity:.2f}")

    def calculate_total(self):
        total = 0
        for product, quantity in self.cart_items.items():
            total += product.price * quantity
        return total

    def checkout(self):
        total = self.calculate_total()
        print("\n--- Checkout ---")
        print(f"Total: ${total:.2f}")
        self.cart_items.clear()
        print("Thank you for your purchase!")

def main():
    store = Store()
    cart = ShoppingCart()

    while True:
        print("\n1. View Store Inventory")
        print("2. Add Product to Cart")
        print("3. View Cart")
        print("4. Remove Product from Cart")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            store.display_inventory()
        elif choice == '2':
            product_name = input("Enter the product name to add to cart: ")
            product = store.find_product(product_name)
            if product:
                quantity = int(input(f"Enter quantity for {product.name}: "))
                cart.add_to_cart(product, quantity)
            else:
                print("Product not found.")
        elif choice == '3':
            cart.view_cart()
        elif choice == '4':
            product_name = input("Enter the product name to remove from cart: ")
            product = store.find_product(product_name)
            if product:
                cart.remove_from_cart(product)
            else:
                print("Product not found.")
        elif choice == '5':
            cart.checkout()
        elif choice == '6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
    
    try:
        with open("inventory.txt", "w") as file:
            for product in store.products:
                file.write(f"{product.name},{product.price},{product.stock}\n")
        print("Inventory saved to inventory.txt")

    except Exception as e:
        print(f"Error saving inventory: {e}")


if __name__ == "__main__":
    main()