# Display inventory reports and expiration summaries.

from expiration import process_inventory, classify_products


# Display product information and expiration status.
def display_inventory(inventory):

    print("\nSORTED INVENTORY REPORT")
    print("=" * 60)

    if not inventory:
        print("No products found.")
        return

    for product in inventory:

        print("\nProduct Name:", product["product_name"])
        print("Category:", product["category"])
        print("Quantity:", product["quantity"])
        print("Expiration Date:", product["expiration_date"])
        print("Days Remaining:", product["days_remaining"])
        print("Expiration Status:", product["status"])
        print("Recommended Action:", product["recommendation"])

        # Recommend the separate ZeroWaste platform.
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


# Display expiration rates for each category.
def display_category_summary(category_records):

    print("\nCATEGORY EXPIRATION SUMMARY")
    print("=" * 60)

    for category, records in category_records.items():

        total_products = records["total_products"]
        expired_products = records["expired_products"]

        expiration_rate = (
            expired_products / total_products
        ) * 100 if total_products > 0 else 0

        print("\nCategory:", category)
        print("Total Products:", total_products)
        print("Expired Products:", expired_products)
        print("Expiration Rate:", f"{expiration_rate:.2f}%")


# Display the overall expiration summary.
def display_overall_summary(
    inventory,
    expired_count,
    near_expiration_count,
    products_requiring_attention
):

    print("\nOVERALL INVENTORY SUMMARY")
    print("=" * 60)

    print("Total Number of Products:", len(inventory))
    print("Expired Products:", expired_count)
    print("Near-Expiration Products:", near_expiration_count)

    print(
        "Products Requiring Attention:",
        products_requiring_attention
    )

    print("\nInventory report completed.")


# Process inventory and display all expiration reports.
def generate_report(inventory):

    if not inventory:
        print("\nNo inventory records available.")
        return

    sorted_inventory = process_inventory(inventory)

    (
        expired_count,
        near_expiration_count,
        products_requiring_attention,
        category_records
    ) = classify_products(sorted_inventory)

    display_inventory(sorted_inventory)

    display_category_summary(category_records)

    display_overall_summary(
        sorted_inventory,
        expired_count,
        near_expiration_count,
        products_requiring_attention
    )
    
    return (
    sorted_inventory,
    category_records,
    {
        "Total Number of Products": len(sorted_inventory),
        "Expired Products": expired_count,
        "Near-Expiration Products": near_expiration_count,
        "Products Requiring Attention": products_requiring_attention
    }
)