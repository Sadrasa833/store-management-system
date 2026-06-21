import json
import os


class Product:
    """Represents a product in the store"""

    def __init__(self,name: str,price: float,stock: int,category: str):
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category

    def to_dict(self) -> dict:
        """Convert product object to dictionary"""

        return {
            "name": self.name,
            "price": self.price,
            "stock": self.stock,
            "category": self.category
        }

    @staticmethod
    def from_dict(data: dict):
        """Create product object from dictionary"""

        return Product(
            data["name"],
            data["price"],
            data["stock"],
            data["category"]
        )

    def __str__(self) -> str:
        return (
            f"{self.name} | "
            f"Category: {self.category} | "
            f"Price: ${self.price:.2f} | "
            f"Stock: {self.stock}"
        )


class Store:
    """Store management."""

    def __init__(self):
        self.products: list[Product] = []

    def add_product(self,name: str,price: float,stock: int,category: str) -> None:
        """Add product to store"""

        product = Product(name, price, stock, category)
        self.products.append(product)

    def list_products(self) -> None:
        """Show all products"""

        if not self.products:
            print("❌ No products available.")
            return

        print("\n📦 Available Products:")

        for index, product in enumerate(self.products, start=1):
            print(f"[{index}] {product}")

    def find_product(self, name: str):
        """Find product by name"""

        for product in self.products:
            if product.name.lower() == name.lower():
                return product

        return None

    def save_products(self) -> None:
        """Save products to JSON"""

        data = [product.to_dict() for product in self.products]

        with open("products.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_products(self) -> None:
        """Load products from JSON"""

        if not os.path.exists("products.json"):
            return

        with open("products.json", "r") as file:
            data = json.load(file)

        self.products = [
            Product.from_dict(item)
            for item in data
        ]


class CartItem:
    """Represents item in cart"""

    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity

    def total_price(self) -> float:
        """Calculate item total"""

        return self.product.price * self.quantity


class Cart:
    """Shopping cart"""

    def __init__(self):
        self.items: list[CartItem] = []

    def add_to_cart(
        self,
        product: Product,
        quantity: int
    ) -> None:
        """Add product to cart."""

        if quantity > product.stock:
            print("❌ Not enough stock.")
            return

        for item in self.items:
            if item.product.name.lower() == product.name.lower():
                item.quantity += quantity
                product.stock -= quantity

                print(
                    f"✅ Added {quantity} x "
                    f"{product.name} to cart."
                )
                return

        cart_item = CartItem(product, quantity)
        self.items.append(cart_item)

        product.stock -= quantity

        print(
            f"✅ Added {quantity} x "
            f"{product.name} to cart."
        )

    def remove_from_cart(self, product_name: str) -> None:
        """Remove item from cart."""

        for item in self.items:
            if item.product.name.lower() == product_name.lower():
                item.product.stock += item.quantity

                self.items.remove(item)

                print(f"🗑️ Removed {product_name}.")
                return

        print("❌ Product not found in cart.")

    def view_cart(self) -> None:
        """Display cart."""

        if not self.items:
            print("🛒 Cart is empty.")
            return

        print("\n🛒 Your Cart:")

        for item in self.items:
            print(
                f"- {item.product.name} "
                f"x{item.quantity} "
                f"= ${item.total_price():.2f}"
            )

        print(f"💰 Total: ${self.total_cart_price():.2f}")

    def total_cart_price(self) -> float:
        """Calculate cart total."""

        total = 0

        for item in self.items:
            total += item.total_price()

        return total

    def checkout(self) -> float:
        """Checkout cart."""

        if not self.items:
            print("🛒 Cart is empty.")
            return 0

        print("\n🧾 Final Invoice:")

        for item in self.items:
            print(
                f"- {item.product.name} "
                f"x{item.quantity} "
                f"= ${item.total_price():.2f}"
            )

        total = self.total_cart_price()

        print(f"💳 Total Amount: ${total:.2f}")
        print("🎉 Thank you for shopping!")

        self.items.clear()

        return total


class Customer:
    """customer"""

    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.purchase_history = []

    def to_dict(self) -> dict:
        """Convert customer to dictionary"""

        return {
            "username": self.username,
            "password": self.password,
            "purchase_history": self.purchase_history
        }

    @staticmethod
    def from_dict(data: dict):
        """Create customer from dictionary."""

        customer = Customer(
            data["username"],
            data["password"]
        )

        customer.purchase_history = data["purchase_history"]

        return customer


class CustomerManager:
    """Manage customers"""

    def __init__(self):
        self.customers: list[Customer] = []

    def register(self) -> None:
        """Register new customer"""

        print("\n📝 Register")

        username = input("Enter username: ")
        password = input("Enter password: ")

        for customer in self.customers:
            if customer.username == username:
                print("❌ Username already exists.")
                return

        new_customer = Customer(username, password)

        self.customers.append(new_customer)

        self.save_customers()

        print("✅ Registration successful.")

    def login(self):
        """Customer login"""

        print("\n🔐 Customer Login")

        username = input("Username: ")
        password = input("Password: ")

        for customer in self.customers:
            if (
                customer.username == username
                and customer.password == password
            ):
                print(f"✅ Welcome {username}!")
                return customer

        print("❌ Invalid username or password.")
        return None

    def save_customers(self) -> None:
        """Save customers to JSON"""

        data = [
            customer.to_dict()
            for customer in self.customers
        ]

        with open("customers.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_customers(self) -> None:
        """Load customers from JSON"""

        if not os.path.exists("customers.json"):
            return

        with open("customers.json", "r") as file:
            data = json.load(file)

        self.customers = [
            Customer.from_dict(item)
            for item in data
        ]


def manager_panel(store: Store) -> None:
    """Manager section"""

    print("\n🔐 Manager Login")

    username = input("Username: ")
    password = input("Password: ")

    if username != "admin" or password != "1234":
        print("❌ Wrong username or password.")
        return

    while True:

        print("\n📦 MANAGER PANEL")
        print("1. Add Product")
        print("2. View Products")
        print("3. Back")

        choice = input("Choice: ")

        if choice == "1":

            name = input("Product name: ")
            category = input("Category: ")

            try:
                price = float(input("Price: "))
                stock = int(input("Stock: "))

                store.add_product(
                    name,
                    price,
                    stock,
                    category
                )

                store.save_products()

                print("✅ Product added successfully.")

            except ValueError:
                print("❌ Invalid input.")

        elif choice == "2":
            store.list_products()

        elif choice == "3":
            break

        else:
            print("❌ Invalid choice.")


def customer_panel(
    store: Store,
    customer: Customer,
    customer_manager: CustomerManager
) -> None:
    """Customer section"""

    cart = Cart()

    while True:

        print("\n🛍️ CUSTOMER PANEL")
        print("1. View Products")
        print("2. Add To Cart")
        print("3. Remove From Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Purchase History")
        print("7. Logout")

        choice = input("Choice: ")

        if choice == "1":
            store.list_products()

        elif choice == "2":

            product_name = input("Enter product name: ")

            product = store.find_product(product_name)

            if not product:
                print("❌ Product not found.")
                continue

            try:
                quantity = int(input("Quantity: "))

                if quantity <= 0:
                    print("❌ Quantity must be positive.")
                    continue

                cart.add_to_cart(product, quantity)

                store.save_products()

            except ValueError:
                print("❌ Invalid quantity.")

        elif choice == "3":

            product_name = input(
                "Enter product name to remove: "
            )

            cart.remove_from_cart(product_name)

            store.save_products()

        elif choice == "4":
            cart.view_cart()

        elif choice == "5":

            total = cart.checkout()

            if total > 0:

                customer.purchase_history.append(
                    f"Purchase Total: ${total:.2f}"
                )

                customer_manager.save_customers()

                store.save_products()

        elif choice == "6":

            print("\n📜 Purchase History")

            if not customer.purchase_history:
                print("No purchases yet.")

            else:
                for history in customer.purchase_history:
                    print(history)

        elif choice == "7":
            print("👋 Logout successful.")
            break

        else:
            print("❌ Invalid choice.")


def main():
    """Main function"""

    store = Store()
    store.load_products()

    customer_manager = CustomerManager()
    customer_manager.load_customers()

    while True:

        print("\n=================================")
        print("🛍️ MINI STORE MANAGEMENT SYSTEM")
        print("=================================")

        print("\n1. Store Manager")
        print("2. Customer")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            manager_panel(store)

        elif choice == "2":

            while True:

                print("\n👤 CUSTOMER MENU")
                print("1. Register")
                print("2. Login")
                print("3. Back")

                customer_choice = input("Choice: ")

                if customer_choice == "1":

                    customer_manager.register()

                elif customer_choice == "2":

                    customer = customer_manager.login()

                    if customer:
                        customer_panel(
                            store,
                            customer,
                            customer_manager
                        )

                elif customer_choice == "3":
                    break

                else:
                    print("❌ Invalid choice.")

        elif choice == "3":

            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    main()
