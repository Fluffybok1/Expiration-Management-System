
# Manage product records in the inventory.

from storage import save_inventory
from utils import get_category, get_expiration_date, get_quantity


def display_product_list(inventory):
    """Display inventory records for product selection."""

    # Check whether inventory records are available for selection.
    if not inventory:
        print("\nNo products available.")
        return

    # Display each product with its corresponding selection number.
    print("\nPRODUCT LIST")
    print("=" * 50)

    for index, product in enumerate(inventory, start=1):
        print(f"{index}. {product['product_name']} ({product['category']})")


def select_product(inventory):
    """Get the selected product using its list number."""

    # Prevent product selection when the inventory is empty.
    if not inventory:
        print("\nNo products available.")
        return None

    display_product_list(inventory)

    # Validate the product number entered by the user.
    while True:
        try:
            choice = int(input("\nSelect product number: "))
            if 1 <= choice <= len(inventory):
                return choice - 1
            print("Invalid product number.")
        except ValueError:
            print("Please enter a valid number.")


def add_product(inventory):
    """Add a new product to the inventory."""
    print("\nADD NEW PRODUCT")
    print("=" * 40)

    # Get and validate the new product name.
    product_name = input("Enter product name: ").strip()
    if not product_name:
        print("Product name cannot be empty.")
        return

    # Collect the category, quantity, and expiration date.
    category = get_category()
    quantity = get_quantity()
    expiration_date = get_expiration_date()

    # Organize the collected information into a product record.
    new_product = {
        "product_name": product_name,
        "category": category,
        "quantity": quantity,
        "expiration_date": expiration_date,
    }

    # Add the new record and save the updated inventory.
    inventory.append(new_product)
    save_inventory(inventory)
    print("\nProduct successfully added.")


def edit_product(inventory):
    """Edit the information of an existing product."""
    print("\nEDIT PRODUCT")
    print("=" * 40)

    # Get the product record selected for editing.
    product_index = select_product(inventory)
    if product_index is None:
        return

    product = inventory[product_index]

    # Allow the user to update product details or keep current values.
    print("\nEnter new information.")
    print("Press Enter to keep the current value.")

    new_name = input(f"Product name [{product['product_name']}]: ").strip()
    if new_name:
        product["product_name"] = new_name

    product["category"] = get_category(product["category"])
    product["quantity"] = get_quantity(product["quantity"])
    product["expiration_date"] = get_expiration_date(product["expiration_date"])

    # Save the updated product information to the JSON file.
    save_inventory(inventory)
    print("\nProduct successfully updated.")


def delete_product(inventory):
    """Delete a selected product from the inventory."""
    print("\nDELETE PRODUCT")
    print("=" * 40)

    # Get the product record selected for deletion.
    product_index = select_product(inventory)
    if product_index is None:
        return

    product = inventory[product_index]
    print("\nSelected Product:", product["product_name"])

    # Ask for confirmation before removing the selected product.
    confirmation = input(
        "Are you sure you want to delete this product? (Y/N): "
    ).strip().upper()

    # Remove the confirmed product and save the updated inventory.
    if confirmation == "Y":
        deleted_product = inventory.pop(product_index)
        save_inventory(inventory)
        print(f"\n{deleted_product['product_name']} was successfully deleted.")
    else:
        print("\nDeletion cancelled.")
