
# Main program for the Product Expiration Management System.

from inventory import add_product, delete_product, edit_product
from reporting import generate_report, handle_export
from storage import load_inventory


def main():
    """Display available inventory management operations."""

    # Load existing product records from the JSON file.
    inventory = load_inventory()

    # Stop the program if the inventory file cannot be loaded.
    if inventory is None:
        print("Program stopped to protect existing inventory data.")
        return

    # Display the main menu and handle the user's selected operation.
    while True:
        print("\nPRODUCT EXPIRATION MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. View Inventory and Expiration Report")
        print("2. Add New Product")
        print("3. Edit Product")
        print("4. Delete Product")
        print("5. Exit")

        # Get the user's menu selection.
        choice = input("\nEnter your choice: ").strip()

        # Generate and export the inventory expiration report.
        if choice == "1":
            report_data = generate_report(inventory)
            if report_data is not None:
                sorted_inventory, category_summary, overall_summary = report_data
                handle_export(sorted_inventory, category_summary, overall_summary)

        # Add a new product record to the inventory.
        elif choice == "2":
            add_product(inventory)

        # Update the information of an existing product.
        elif choice == "3":
            edit_product(inventory)

        # Remove a selected product from the inventory.
        elif choice == "4":
            delete_product(inventory)

        # End the program when the user chooses to exit.
        elif choice == "5":
            print("\nThank you for using the system.")
            break

        # Handle menu selections that do not match the available options.
        else:
            print("\nInvalid choice. Please try again.")


# Run the main program when this file is executed directly.
if __name__ == "__main__":
    main()
