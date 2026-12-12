
# Store configuration constants and handle inventory persistence using JSON.

import json
from pathlib import Path


# Define the JSON file used to store inventory records.
FILE_NAME = Path("inventory.json")


# Set the monitoring thresholds for each product category.
EXPIRATION_THRESHOLDS = {
    "Fresh Produce": 3,
    "Dairy": 7,
    "Meat": 3,
    "Frozen Foods": 14,
    "Packaged Beverages": 14,
    "Canned and Packaged Goods": 30,
    "Other": 7,
}


def save_inventory(inventory):
    """Save inventory records to the JSON file."""

    # Write the updated inventory records to the JSON file.
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)


def load_inventory():
    """Load existing inventory records from JSON."""

    # Create an empty inventory file when no file exists.
    if not FILE_NAME.exists():
        save_inventory([])
        return []

    try:
        # Read and convert the saved JSON data into Python records.
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            inventory = json.load(file)

        # Check whether the loaded inventory has the correct list format.
        if not isinstance(inventory, list):
            raise ValueError("Inventory data must be a list.")

        return inventory

    # Handle invalid JSON data, file access errors, and incorrect data formats.
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print("\nUnable to load inventory:", error)
        return None
