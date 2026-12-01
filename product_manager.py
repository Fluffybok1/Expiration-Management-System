# Manage product records in the inventory.

from input_helpers import (
    get_category,
    get_quantity,
    get_expiration_date
)

from storage import save_inventory


# Display inventory records for product selection.
def display_product_list(inventory):

    if not inventory:
        print("\nNo products available.")
        return

    print("\nPRODUCT LIST")
    print("=" * 50)

    for index, product in enumerate(inventory, start=1):

        print(
            f"{index}. {product['product_name']} "
            f"({product['category']})"
        )


# Get the selected product using its list number.
def select_product(inventory):

    if not inventory:
        print("\nNo products available.")
        return None

    display_product_list(inventory)

    while True:

        try:
            choice = int(input("\nSelect product number: "))

            if 1 <= choice <= len(inventory):
                return choice - 1

            print("Invalid product number.")

        except ValueError:
            print("Please enter a valid number.")


# Add a new product to the inventory.
def add_product(inventory):

    print("\nADD NEW PRODUCT")
    print("=" * 40)

    product_name = input("Enter product name: ").strip()

    if not product_name:
        print("Product name cannot be empty.")
        return

    category = get_category()
    quantity = get_quantity()
    expiration_date = get_expiration_date()

    new_product = {
        "product_name": product_name,
        "category": category,
        "quantity": quantity,
        "expiration_date": expiration_date
    }

    inventory.append(new_product)

    save_inventory(inventory)

    print("\nProduct successfully added.")


# Edit the information of an existing product.
def edit_product(inventory):

    print("\nEDIT PRODUCT")
    print("=" * 40)

    product_index = select_product(inventory)

    if product_index is None:
        return

    product = inventory[product_index]

    print("\nEnter new information.")
    print("Press Enter to keep the current value.")

    new_name = input(
        f"Product name [{product['product_name']}]: "
    ).strip()

    if new_name:
        product["product_name"] = new_name

    product["category"] = get_category(
        product["category"]
    )

    product["quantity"] = get_quantity(
        product["quantity"]
    )

    product["expiration_date"] = get_expiration_date(
        product["expiration_date"]
    )

    save_inventory(inventory)

    print("\nProduct successfully updated.")


# Delete a selected product from the inventory.
def delete_product(inventory):

    print("\nDELETE PRODUCT")
    print("=" * 40)

    product_index = select_product(inventory)

    if product_index is None:
        return

    product = inventory[product_index]

    print("\nSelected Product:", product["product_name"])

    confirmation = input(
        "Are you sure you want to delete this product? (Y/N): "
    ).strip().upper()

    if confirmation == "Y":

        deleted_product = inventory.pop(product_index)

        save_inventory(inventory)

        print(
            f"\n{deleted_product['product_name']} "
            "was successfully deleted."
        )

    else:
        print("\nDeletion cancelled.")