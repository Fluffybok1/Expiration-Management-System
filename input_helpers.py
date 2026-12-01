# Handle and validate user input.

from datetime import date
from settings import expiration_thresholds


# Get a valid positive quantity from the user.
def get_quantity(current_quantity=None):

    while True:

        if current_quantity is not None:
            user_input = input(
                f"Enter quantity [{current_quantity}]: "
            )

            if user_input.strip() == "":
                return current_quantity

        else:
            user_input = input("Enter quantity: ")

        try:
            quantity = int(user_input)

            if quantity > 0:
                return quantity

            print("Quantity must be greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")


# Get a valid expiration date from the user.
def get_expiration_date(current_date=None):

    while True:

        if current_date is not None:
            user_input = input(
                f"Enter expiration date [{current_date}]: "
            )

            if user_input.strip() == "":
                return current_date

        else:
            user_input = input(
                "Enter expiration date (YYYY-MM-DD): "
            )

        try:
            expiration_date = date.fromisoformat(user_input)
            return expiration_date.isoformat()

        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")


# Display categories and get the user's selection.
def get_category(current_category=None):

    categories = list(expiration_thresholds.keys())

    print("\nPRODUCT CATEGORIES")

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    while True:

        if current_category is not None:
            choice = input(
                f"Select category [{current_category}]: "
            )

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