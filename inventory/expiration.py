
# Calculate expiration dates and classify inventory records.

from datetime import date

from storage import EXPIRATION_THRESHOLDS
from .sorting import merge_sort


def process_inventory(inventory):
    """Calculate remaining days and sort inventory."""
    processed_products = []

    # Calculate the remaining days without changing the original records.
    for product in inventory:
        processed_product = product.copy()
        expiration_date = date.fromisoformat(processed_product["expiration_date"])
        processed_product["days_remaining"] = (expiration_date - date.today()).days
        processed_products.append(processed_product)

    # Sort processed products according to their remaining days.
    return merge_sort(processed_products)


def classify_products(inventory):
    """Classify products and generate recommendations."""
    expired_count = 0
    near_expiration_count = 0
    products_requiring_attention = 0
    category_records = {}

    # Check each product's category and remaining days before classification.
    for product in inventory:
        category = product["category"]
        days_remaining = product["days_remaining"]
        threshold = EXPIRATION_THRESHOLDS.get(category, 7)

        # Create a category summary record when it does not exist.
        if category not in category_records:
            category_records[category] = {
                "total_products": 0,
                "expired_products": 0,
            }

        # Update the total number of products in the current category.
        category_records[category]["total_products"] += 1

        # Identify expired products and assign the appropriate recommendation.
        if days_remaining < 0:
            status = "Expired"
            recommendation = (
                "Remove from active selling inventory "
                "and follow store procedures."
            )
            expired_count += 1
            category_records[category]["expired_products"] += 1

        # Identify products within their category's monitoring threshold.
        elif days_remaining <= threshold:
            status = "Near Expiration"
            recommendation = (
                "Review possible promotional markdowns "
                "or eligible redistribution."
            )
            near_expiration_count += 1

        # Assign the regular monitoring status to other products.
        else:
            status = "Not Near Expiration"
            recommendation = "Continue regular monitoring."

        # Count products that require attention and store their classifications.
        if status in ["Expired", "Near Expiration"]:
            products_requiring_attention += 1

        product["status"] = status
        product["recommendation"] = recommendation

    # Return expiration counts and category summary records.
    return (
        expired_count,
        near_expiration_count,
        products_requiring_attention,
        category_records,
    )
