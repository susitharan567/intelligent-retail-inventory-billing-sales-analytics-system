class Product(object):
    """Base class representing a retail product."""

    def __init__(self, sku, name, price, stock):
        assert price > 0, "Price must be greater than zero"
        assert stock >= 0, "Stock cannot be negative"

        self.sku = sku
        self.name = name.strip()
        self.price = float(price)
        self.stock = int(stock)

    def calculate_price(self, quantity):
        """Calculate the product price."""
        return self.price * quantity

    def get_details(self):
        return (
            f"{self.sku} | {self.name} | "
            f"₹{self.price:.2f} | Stock: {self.stock}"
        )

    def to_dict(self):
        return {
            "type": "standard",
            "sku": self.sku,
            "name": self.name,
            "price": self.price,
            "stock": self.stock
        }


class PhysicalProduct(Product):
    """Represents a physical product."""

    def __init__(self, sku, name, price, stock, weight):
        super().__init__(sku, name, price, stock)
        self.weight = float(weight)

    def calculate_price(self, quantity):
        # Physical products include a packaging charge.
        return super().calculate_price(quantity) + (20 * quantity)

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "physical"
        data["weight"] = self.weight
        return data


class DigitalProduct(Product):
    """Represents a digital product."""

    def calculate_price(self, quantity):
        # Digital products receive a 10% discount.
        return super().calculate_price(quantity) * 0.90

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "digital"
        return data


def create_product(data):
    """Reconstruct a product from stored dictionary data."""

    product_type = data.get("type", "standard")

    if product_type == "physical":
        return PhysicalProduct(
            data["sku"],
            data["name"],
            data["price"],
            data["stock"],
            data["weight"]
        )

    if product_type == "digital":
        return DigitalProduct(
            data["sku"],
            data["name"],
            data["price"],
            data["stock"]
        )

    return Product(
        data["sku"],
        data["name"],
        data["price"],
        data["stock"]
    )