class RetailError(Exception):
    """Base exception for the retail management system."""
    pass


class ProductNotFoundError(RetailError):
    """Raised when a product does not exist."""
    pass


class InsufficientStockError(RetailError):
    """Raised when requested quantity exceeds available stock."""
    pass


class InvalidProductError(RetailError):
    """Raised when product details are invalid."""
    pass