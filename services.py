from datetime import datetime
from functools import reduce

from models import create_product
from exceptions import (
    ProductNotFoundError,
    InsufficientStockError,
    InvalidProductError
)


class InventoryService:

    def __init__(self, storage):
        self.storage = storage
        self.products = {}

        self.load_inventory()

    def load_inventory(self):
        """Load saved products into memory."""

        records = self.storage.load_products()

        for data in records:
            product = create_product(data)
            self.products[product.sku] = product

    def save_inventory(self):
        records = [
            product.to_dict()
            for product in self.products.values()
        ]

        self.storage.save_products(records)

    def add_product(self, product):
        if not product.sku.strip() or not product.name.strip():
            raise InvalidProductError(
                "Product ID and name are required."
            )

        if product.sku in self.products:
            raise InvalidProductError(
                "Product ID already exists."
            )

        self.products[product.sku] = product
        self.save_inventory()

    def get_product(self, sku):
        if sku not in self.products:
            raise ProductNotFoundError(
                f"Product {sku} was not found."
            )

        return self.products[sku]

    def list_products(self):
        for product in self.products.values():
            print(product.get_details())

    def sell_product(self, sku, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        product = self.get_product(sku)

        if quantity > product.stock:
            raise InsufficientStockError(
                f"Only {product.stock} units are available."
            )

        unit_price = product.calculate_price(1)
        total = product.calculate_price(quantity)

        product.stock -= quantity
        self.save_inventory()

        sale = {
            "sale_id": datetime.now().strftime(
                "SALE%Y%m%d%H%M%S%f"
            ),
            "sku": product.sku,
            "product": product.name,
            "quantity": quantity,
            "unit_price": unit_price,
            "total": total,
            "date": datetime.now().isoformat(timespec="seconds")
        }

        self.storage.append_sale(sale)

        return sale


class InventoryAnalytics:

    def __init__(self, inventory, storage):
        self.inventory = inventory
        self.storage = storage

    def low_stock_products(self, threshold=5):
        """Use filter and lambda to identify low-stock products."""

        return list(filter(
            lambda product: product.stock <= threshold,
            self.inventory.products.values()
        ))

    def product_names(self):
        """Use map to transform product names."""

        return list(map(
            lambda product: product.name.upper(),
            self.inventory.products.values()
        ))

    def stock_status(self):
        products = list(self.inventory.products.values())

        if not products:
            return "No products available."

        low_stock = any(
            product.stock <= 5 for product in products
        )

        sufficient_stock = all(
            product.stock > 0 for product in products
        )

        return {
            "low_stock_exists": low_stock,
            "all_products_available": sufficient_stock
        }

    def sales_report(self):
        """Process sales using a generator and reduce."""

        sales = self.storage.sales_generator()

        total_revenue = reduce(
            lambda total, sale: total + sale["total"],
            sales,
            0
        )

        return total_revenue

    def recent_sales(self, limit=5):
        """Return the most recent sales without loading everything."""

        recent = []

        for sale in self.storage.sales_generator():
            recent.append(sale)

            if len(recent) > limit:
                recent.pop(0)

        return recent