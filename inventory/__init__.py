
# Organize and expose the main functions of the inventory package.

from .expiration import classify_products, process_inventory
from .manager import add_product, delete_product, edit_product
from .sorting import merge_sort


# Define the functions available for import from this package.
__all__ = [
    "add_product",
    "edit_product",
    "delete_product",
    "process_inventory",
    "classify_products",
    "merge_sort",
]
