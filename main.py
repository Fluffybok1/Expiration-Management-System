# Main program for the Product Expiration Management System.

from storage import load_inventory
from product_manager import (
    add_product,
    edit_product,
    delete_product
)
from reports import generate_report
from exporting_report import exporting_report 

# Display available inventory management operations.
def main():

    inventory = load_inventory()

    if inventory is None:
        print("Program stopped to protect existing inventory data.")
        return

    while True:

        print("\nPRODUCT EXPIRATION MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. View Inventory and Expiration Report")
        print("2. Add New Product")
        print("3. Edit Product")
        print("4. Delete Product")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            sorted_inventory, category_summary, overall_summary = generate_report(inventory)
            
            export_choice = input("""\nDo you want to download this report as CSV file? \n\n1. Yes\n2. No \n\nEnter your choice: """).strip()
            if export_choice == "1":               
                print("Exporting report...")
                exporting_report(sorted_inventory, category_summary, overall_summary, "inventory_report.csv")                                
            elif export_choice == "2":
                print("Report download cancelled.")
            else:
                print("Invalid choice.")
            
        elif choice == "2":

            add_product(inventory)

        elif choice == "3":

            edit_product(inventory)

        elif choice == "4":

            delete_product(inventory)

        elif choice == "5":

            print("\nThank you for using the system.")
            break

        else:

            print("\nInvalid choice. Please try again.")


# Start program execution.
if __name__ == "__main__":
    main()