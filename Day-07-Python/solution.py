class InventoryManagement:
    def __init__(self):
        self.products = {}

    def add_product(self):
        try:
            product_id = int(input("Enter Product ID: "))
            if product_id in self.products:
                print("Product ID already exists.")
                return

            name = input("Enter Product Name: ").strip()

            if not name:
                print("Product name cannot be empty.")
                return

            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Quantity: "))

            if price <= 0 or quantity < 0:
                print("Invalid price or quantity.")
                return

            self.products[product_id] = {
                "name": name,
                "price": price,
                "quantity": quantity
            }

            print("Product added successfully.")

        except ValueError:
            print("Please enter valid details.")

    def view_products(self):
        if not self.products:
            print("No products available.")
            return

        for product_id, details in self.products.items():
            print(f"Product ID: {product_id}")
            print(f"Name: {details['name']}")
            print(f"Price: {details['price']}")
            print(f"Quantity: {details['quantity']}")

    def search_product(self):
        try:
            product_id = int(input("Enter Product ID: "))
            product = self.products.get(product_id)

            if product:
                print(product)
            else:
                print("Product not found")
        except ValueError:
            print("Invalid Product ID.")

    def update_quantity(self):
        try:
            product_id = int(input("Enter Product ID: "))
            if product_id not in self.products:
                print("product not found.")
                return

            quantity = int(input("Enter new quantity: "))
            if quantity < 0:
                print("Quantity cannot be negatice.")
                return

            self.products[product_id]["quantity"] = quantity
            print("Quantity update successfully.")
        except ValueError:
            print("Invalid input.")

    def sell_product(self):
        try:
            product_id = int(input("Enter Product ID: "))

            if product_id not in self.products:
                print("Product not found")
                return
            quantity = int(input("Enter selling quantity: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                return

            available = self.products[product_id]["quantity"]
            if quantity > available:
                print("Insufficient stock.")
                return
            self.products[product_id]["quantity"] -= quantity
            print("Product sold successfully.")

        except ValueError:
            print("Invalid input.")

    def delete_product(self):
        try:
            product_id = int(input("Enter Product ID: "))
            if product_id in self.products:
                del self.products[product_id]
                print("Product deleted successfully.")
            else:
                print("Product not found")
        except ValueError:
            print("Invalid product ID.")        

def main():
        inventory = InventoryManagement()

        while True:
            print("--- Inventory Management System ---")
            print("1. Add Product")
            print("2. View Product")
            print("3. Search Product")
            print("4. Update Quantity")
            print("5. Sell Product")
            print("6. Delete Product")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                inventory.add_product()
            elif choice == "2":
                inventory.view_products()
            elif choice == "3":
                inventory.search_product()
            elif choice == "4":
                inventory.update_quantity()
            elif choice == "5":
                inventory.sell_product()
            elif choice == "6":
                inventory.delete_product()
            elif choice == "7":
                print("Program closed.")
                return
            else:
                print("Invalid choice.")
if __name__ == "__main__":
    main()
