
from datetime import datetime
import math


# ==========================================
# CLASS 1: PRODUCT
# ==========================================

class Product:

    def __init__(self, name, price, quantity):

        name = name.strip()

        if not name:
            raise ValueError("Product name cannot be empty.")

        if not math.isfinite(price) or price <= 0:
            raise ValueError("Price must be a positive number.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity


# ==========================================
# CLASS 2: BILL
# ==========================================

class Bill:

    def __init__(self, tax_rate=18):

        self.products = []
        self.tax_rate = tax_rate

    # Add product

    def add_product(self, product):

        self.products.append(product)
        print(f"{product.name} added successfully!")

    # View products

    def view_products(self):

        if not self.products:
            print("\nYour cart is empty.")
            return

        print("\n" + "=" * 65)
        print("                 PRODUCT LIST")
        print("=" * 65)

        print(f"{'Name':<20}{'Price':>12}{'Qty':>8}{'Total':>15}")
        print("-" * 65)

        for product in self.products:

            print(
                f"{product.name:<20}"
                f"{product.price:>12.2f}"
                f"{product.quantity:>8}"
                f"{product.calculate_total():>15.2f}"
            )

        print("=" * 65)

    # Remove product

    def remove_product(self, name):

        for product in self.products:

            if product.name.lower() == name.lower():

                self.products.remove(product)
                print(f"{product.name} removed successfully!")
                return

        print("Product not found.")

    # Calculate subtotal

    def calculate_subtotal(self):

        return sum(
            product.calculate_total()
            for product in self.products
        )

    # Calculate GST

    def calculate_tax(self):

        return self.calculate_subtotal() * self.tax_rate / 100

    # Calculate final amount

    def calculate_final_total(self):

        return self.calculate_subtotal() + self.calculate_tax()

    # Generate invoice

    def display_bill(self):

        if not self.products:
            print("\nCannot generate invoice. Cart is empty.")
            return

        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        final_total = self.calculate_final_total()

        print("\n")
        print("=" * 65)
        print("                     MY SHOP")
        print("                 CUSTOMER INVOICE")
        print("=" * 65)

        print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

        print("-" * 65)

        print(
            f"{'Product':<20}"
            f"{'Price':>12}"
            f"{'Qty':>8}"
            f"{'Total':>15}"
        )

        print("-" * 65)

        for product in self.products:

            print(
                f"{product.name:<20}"
                f"{product.price:>12.2f}"
                f"{product.quantity:>8}"
                f"{product.calculate_total():>15.2f}"
            )

        print("-" * 65)

        print(f"{'Subtotal:':>45} Rs. {subtotal:>12.2f}")
        print(f"{'GST (' + str(self.tax_rate) + '%):':>45} Rs. {tax:>12.2f}")

        print("-" * 65)

        print(f"{'FINAL AMOUNT:':>45} Rs. {final_total:>12.2f}")

        print("=" * 65)
        print("             Thank you for shopping!")
        print("=" * 65)


# ==========================================
# CLASS 3: BILLING APPLICATION
# ==========================================

class BillingSystem:

    def __init__(self):

        self.bill = Bill(tax_rate=18)

    # Add product through user input

    def add_product_menu(self):

        try:

            print("\n--- ADD PRODUCT ---")

            name = input("Enter product name: ")

            price = float(input("Enter product price: "))

            if not math.isfinite(price) or price <= 0:
                raise ValueError("Enter a valid positive price.")

            quantity = int(input("Enter product quantity: "))

            product = Product(name, price, quantity)

            self.bill.add_product(product)

        except ValueError as error:

            print("Invalid input:", error)

    # Main menu

    def run(self):

        while True:

            print("\n")
            print("=" * 40)
            print("       PYTHON BILLING SYSTEM")
            print("=" * 40)

            print("1. Add Product")
            print("2. View Products")
            print("3. Remove Product")
            print("4. Generate Invoice")
            print("5. Exit")

            print("=" * 40)

            try:

                choice = input("Enter your choice (1-5): ").strip()

                if choice == "1":

                    self.add_product_menu()

                elif choice == "2":

                    self.bill.view_products()

                elif choice == "3":

                    name = input("Enter product name to remove: ").strip()

                    if not name:
                        print("Product name cannot be empty.")
                    else:
                        self.bill.remove_product(name)

                elif choice == "4":

                    self.bill.display_bill()

                elif choice == "5":

                    print("\nThank you for using Python Billing System!")
                    break

                else:

                    print("Invalid choice! Please enter a number from 1 to 5.")

            except (EOFError, KeyboardInterrupt):

                print("\nApplication closed.")
                break


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    app = BillingSystem()
    app.run()
