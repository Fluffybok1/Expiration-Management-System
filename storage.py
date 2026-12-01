# Handle inventory data storage using JSON.

import json
from pathlib import Path


FILE_NAME = Path("inventory.json")


# Save inventory records to the JSON file.
def save_inventory(inventory):

    with open(FILE_NAME, "w") as file:
        json.dump(inventory, file, indent=4)


# Load existing inventory records from JSON.
def load_inventory():

    if not FILE_NAME.exists():
        save_inventory([])
        return []

    try:
        with open(FILE_NAME, "r") as file:
            inventory = json.load(file)

        if not isinstance(inventory, list):
            raise ValueError("Inventory data must be a list.")

        return inventory

    except (json.JSONDecodeError, OSError, ValueError) as error:
        print("\nUnable to load inventory:", error)
        return None