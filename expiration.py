# Calculate expiration dates and classify inventory records.

from datetime import date
from settings import expiration_thresholds
from merge_sort import merge_sort


# Calculate remaining days and sort inventory.
def process_inventory(inventory):

    processed_products = []

    for product in inventory:

        processed_product = product.copy()

        expiration_date = date.fromisoformat(
            processed_product["expiration_date"]
        )

        processed_product["days_remaining"] = (
            expiration_date - date.today()
        ).days

        processed_products.append(processed_product)

    return merge_sort(processed_products)


# Classify products and generate recommendations.
def classify_products(inventory):

    expired_count = 0
    near_expiration_count = 0
    products_requiring_attention = 0

    category_records = {}

    for product in inventory:

        category = product["category"]
        days_remaining = product["days_remaining"]

        threshold = expiration_thresholds.get(category, 7)

        if category not in category_records:

            category_records[category] = {
                "total_products": 0,
                "expired_products": 0
            }

        category_records[category]["total_products"] += 1

        # Identify expired products before near expiration.
        if days_remaining < 0:

            status = "Expired"

            recommendation = (
                "Remove from active selling inventory "
                "and follow store procedures."
            )

            expired_count += 1

            category_records[category]["expired_products"] += 1

        elif days_remaining <= threshold:

            status = "Near Expiration"

            recommendation = (
                "Review possible promotional markdowns "
                "or eligible redistribution."
            )

            near_expiration_count += 1

        else:

            status = "Not Near Expiration"

            recommendation = "Continue regular monitoring."

        # Count products that require staff attention.
        if status in ["Expired", "Near Expiration"]:
            products_requiring_attention += 1

        product["status"] = status
        product["recommendation"] = recommendation

    return (
        expired_count,
        near_expiration_count,
        products_requiring_attention,
        category_records
    )