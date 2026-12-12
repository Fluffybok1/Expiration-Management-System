
# Display inventory reports and expiration summaries.

from inventory import classify_products, process_inventory
from storage import EXPIRATION_THRESHOLDS


# Allow users to select all categories or a specific product category.
def select_report_category():
    """Prompt the user to view all categories or a specific category."""
    categories = list(EXPIRATION_THRESHOLDS.keys())

    print("\nFILTER REPORT BY CATEGORY")
    print("=" * 45)
    print("0. All Categories")
    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    # Validate the selected category number.
    while True:
        choice = input("\nSelect category to view (0 for all): ").strip()
        try:
            selected = int(choice)
            if selected == 0:
                return None
            if 1 <= selected <= len(categories):
                return categories[selected - 1]
            print("Please select a valid category number.")
        except ValueError:
            print("Please enter a valid number.")


# Display sorted product details and their expiration recommendations.
def display_inventory(inventory, selected_category=None):
    """Display product information and expiration status."""
    header = (
        f"SORTED INVENTORY REPORT ({selected_category.upper()})"
        if selected_category
        else "SORTED INVENTORY REPORT (ALL CATEGORIES)"
    )
    print(f"\n{header}")
    print("=" * 60)

    # Check whether the selected category contains products.
    if not inventory:
        print("No products found for this selection.")
        return

    # Print the expiration information for each product.
    for product in inventory:
        print("\nProduct Name:", product["product_name"])
        print("Category:", product["category"])
        print("Quantity:", product["quantity"])
        print("Expiration Date:", product["expiration_date"])
        print("Days Remaining:", product["days_remaining"])
        print("Expiration Status:", product["status"])
        print("Recommended Action:", product["recommendation"])

        # Provide a ZeroWaste recommendation for near-expiration products.
        if product["status"] == "Near Expiration":
            print(
                "\nZeroWaste Recommendation: This product is "
                "approaching its expiration date. Consider "
                "listing it on ZeroWaste with an appropriate "
                "expiration-based discount."
            )
            print(
                "Store Action: Review the product condition "
                "and confirm eligibility before listing."
            )

        print("-" * 60)


# Calculate and display expiration rates for each category.
def display_category_summary(category_records):
    """Display expiration rates for each category."""
    print("\nCATEGORY EXPIRATION SUMMARY")
    print("=" * 60)

    # Handle cases where no category records are available.
    if not category_records:
        print("No category records available.")
        return

    # Calculate the percentage of expired products per category.
    for category, records in category_records.items():
        total_products = records["total_products"]
        expired_products = records["expired_products"]
        expiration_rate = (
            (expired_products / total_products) * 100
            if total_products > 0
            else 0
        )

        print("\nCategory:", category)
        print("Total Products:", total_products)
        print("Expired Products:", expired_products)
        print("Expiration Rate:", f"{expiration_rate:.2f}%")


# Display the total inventory and expiration counts.
def display_overall_summary(
    inventory,
    expired_count,
    near_expiration_count,
    products_requiring_attention,
):
    """Display the overall expiration summary."""
    print("\nOVERALL INVENTORY SUMMARY")
    print("=" * 60)

    print("Total Number of Products:", len(inventory))
    print("Expired Products:", expired_count)
    print("Near-Expiration Products:", near_expiration_count)
    print("Products Requiring Attention:", products_requiring_attention)
    print("\nInventory report completed.")


# Generate the selected category report and organize its results.
def generate_report(inventory):
    """Process inventory, filter by category if chosen, and display reports."""

    # Check whether inventory records are available.
    if not inventory:
        print("\nNo inventory records available.")
        return None

    # Get the user's preferred report category.
    selected_category = select_report_category()

    # Filter inventory records based on the selected category.
    filtered_inventory = (
        [p for p in inventory if p["category"] == selected_category]
        if selected_category
        else inventory
    )

    # Stop report generation when the selected category has no products.
    if not filtered_inventory:
        print(f"\nNo products found under '{selected_category}'.")
        return None

    # Calculate remaining days and sort the selected inventory.
    sorted_inventory = process_inventory(filtered_inventory)

    # Classify products and collect expiration summary records.
    (
        expired_count,
        near_expiration_count,
        products_requiring_attention,
        category_records,
    ) = classify_products(sorted_inventory)

    # Display product details and expiration summaries.
    display_inventory(sorted_inventory, selected_category)
    display_category_summary(category_records)
    display_overall_summary(
        sorted_inventory,
        expired_count,
        near_expiration_count,
        products_requiring_attention,
    )

    # Return report data for CSV and PDF exporting.
    return (
        sorted_inventory,
        category_records,
        {
            "Report Scope": selected_category or "All Categories",
            "Total Number of Products": len(sorted_inventory),
            "Expired Products": expired_count,
            "Near-Expiration Products": near_expiration_count,
            "Products Requiring Attention": products_requiring_attention,
        },
    )
