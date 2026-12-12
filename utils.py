
# Handle and validate user input.

from datetime import date

from storage import EXPIRATION_THRESHOLDS


def get_quantity(current_quantity=None):
    """Get a valid positive quantity from the user."""

    # Request a quantity and preserve the current value when editing.
    while True:
        if current_quantity is not None:
            user_input = input(f"Enter quantity [{current_quantity}]: ")
            if user_input.strip() == "":
                return current_quantity
        else:
            user_input = input("Enter quantity: ")

        # Validate the entered quantity as a positive whole number.
        try:
            quantity = int(user_input)
            if quantity > 0:
                return quantity
            print("Quantity must be greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


def get_expiration_date(current_date=None):
    """Get a valid expiration date from the user."""

    # Request an expiration date and preserve the current value when editing.
    while True:
        if current_date is not None:
            user_input = input(f"Enter expiration date [{current_date}]: ")
            if user_input.strip() == "":
                return current_date
        else:
            user_input = input("Enter expiration date (YYYY-MM-DD): ")

        # Validate the date format and convert it into a standard ISO string.
        try:
            expiration_date = date.fromisoformat(user_input)
            return expiration_date.isoformat()
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")


def get_category(current_category=None):
    """Display categories and get the user's selection."""

    # Retrieve the available product categories from the system settings.
    categories = list(EXPIRATION_THRESHOLDS.keys())

    # Display the available categories for user selection.
    print("\nPRODUCT CATEGORIES")
    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    # Validate the selected category and preserve the current value when editing.
    while True:
        if current_category is not None:
            choice = input(f"Select category [{current_category}]: ")
            if choice.strip() == "":
                return current_category
        else:
            choice = input("Select category: ")

        try:
            choice = int(choice)
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            print("Please select a valid category.")
        except ValueError:
            print("Please enter a number.")
