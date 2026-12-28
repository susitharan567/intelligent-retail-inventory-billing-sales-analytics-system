from models import Product, PhysicalProduct, DigitalProduct
from storage import StorageManager
from services import InventoryService, InventoryAnalytics

from exceptions import (
    RetailError,
    InvalidProductError
)


def display_menu():
    print("\n========== RETAIL MANAGEMENT SYSTEM ==========")
    print("1. Add Standard Product")
    print("2. Add Physical Product")
    print("3. Add Digital Product")
    print("4. View Products")
    print("5. Sell Product")
    print("6. View Low Stock Products")
    print("7. View Product Names")
    print("8. View Stock Status")
    print("9. View Total Sales Revenue")
    print("10. View Recent Sales")
    print("11. Compress Sales Records")
    print("0. Exit")
    print("===============================================")


def get_product_details():
    sku = input("Enter Product ID: ").strip()
    name = input("Enter Product Name: ").strip()
    price = float(input("Enter Product Price: "))
    stock = int(input("Enter Product Stock: "))

    return sku, name, price, stock


def main():

    storage = StorageManager()
    inventory = InventoryService(storage)
    analytics = InventoryAnalytics(inventory, storage)

    print("\nWelcome to the Retail Management System!")

    while True:

        display_menu()

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                sku, name, price, stock = get_product_details()

                product = Product(
                    sku, name, price, stock
                )

                inventory.add_product(product)
                print("Standard product added successfully.")

            elif choice == "2":
                sku, name, price, stock = get_product_details()

                weight = float(input("Enter weight in kg: "))

                product = PhysicalProduct(
                    sku, name, price, stock, weight
                )

                inventory.add_product(product)
                print("Physical product added successfully.")

            elif choice == "3":
                sku, name, price, stock = get_product_details()

                product = DigitalProduct(
                    sku, name, price, stock
                )

                inventory.add_product(product)
                print("Digital product added successfully.")

            elif choice == "4":
                inventory.list_products()

            elif choice == "5":
                sku = input("Enter Product ID: ").strip()
                quantity = int(input("Enter quantity: "))

                sale = inventory.sell_product(sku, quantity)

                print("\n========== CUSTOMER BILL ==========")
                print(f"Sale ID: {sale['sale_id']}")
                print(f"Product: {sale['product']}")
                print(f"Quantity: {sale['quantity']}")
                print(f"Unit Price: ₹{sale['unit_price']:.2f}")
                print(f"Total Amount: ₹{sale['total']:.2f}")
                print("===================================")

            elif choice == "6":
                products = analytics.low_stock_products()

                print("\nLow Stock Products:")

                if not products:
                    print("No low-stock products found.")

                for product in products:
                    print(product.get_details())

            elif choice == "7":
                print("\nProduct Names:")

                for name in analytics.product_names():
                    print(name)

            elif choice == "8":
                print(analytics.stock_status())

            elif choice == "9":
                revenue = analytics.sales_report()

                print(f"Total Sales Revenue: ₹{revenue:.2f}")

            elif choice == "10":
                print("\nRecent Sales:")

                for sale in analytics.recent_sales():
                    print(
                        f"{sale['product']} | "
                        f"Qty: {sale['quantity']} | "
                        f"Total: ₹{sale['total']:.2f}"
                    )

            elif choice == "11":
                backup = storage.compress_sales()

                print(f"Sales records compressed: {backup}")

            elif choice == "0":
                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice. Please try again.")
                continue

        except ValueError as error:
            print(f"Invalid input: {error}")

        except (RetailError, AssertionError) as error:
            print(f"Application error: {error}")

        except (OSError, TypeError, KeyError) as error:
            print(f"Unexpected processing error: {error}")


if __name__ == "__main__":
    main()