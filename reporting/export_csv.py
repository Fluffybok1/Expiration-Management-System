
# Export inventory and expiration reports into CSV format.

import csv


def exporting_report_csv(sorted_inventory, category_records, overall_summary, output_file):
    """Export the inventory report as a CSV file."""

    # Open the output file and prepare the CSV writer.
    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        # Write the sorted inventory report and its column headings.
        writer.writerow(["SORTED INVENTORY REPORT"])
        writer.writerow([
            "Product Name",
            "Category",
            "Quantity",
            "Expiration Date",
            "Days Remaining",
            "Expiration Status",
            "Recommended Action",
        ])

        # Export the details of each sorted product.
        for product in sorted_inventory:
            writer.writerow([
                product["product_name"],
                product["category"],
                product["quantity"],
                product["expiration_date"],
                product["days_remaining"],
                product["status"],
                product["recommendation"],
            ])

        writer.writerow([])

        # Write the category expiration summary and its column headings.
        writer.writerow(["CATEGORY EXPIRATION SUMMARY"])
        writer.writerow([
            "Category",
            "Total Products",
            "Expired Products",
            "Expiration Rate",
        ])

        # Calculate and export the expiration rate for each category.
        for category, records in category_records.items():
            total = records["total_products"]
            expired = records["expired_products"]
            rate = (expired / total) * 100 if total > 0 else 0
            writer.writerow([category, total, expired, f"{rate:.2f}%"])

        writer.writerow([])

        # Write the overall inventory summary and its recorded values.
        writer.writerow(["OVERALL INVENTORY SUMMARY"])
        writer.writerow(["Metric", "Value"])

        for metric, value in overall_summary.items():
            writer.writerow([metric, value])

    # Confirm that the CSV report was successfully created.
    print(f"\nReport successfully exported to {output_file}!")
