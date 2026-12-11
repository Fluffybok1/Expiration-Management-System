
import csv
import time
from file_naming import generate_filename
#function for exporting the report in csv format
def exporting_report_csv(sorted_inventory, category_records, overall_summary):
    
    output_file = generate_filename("csv")
    
    with open(output_file, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        # SORTED INVENTORY REPORT
        writer.writerow(["SORTED INVENTORY REPORT"])
        writer.writerow([
            "Product Name",
            "Category",
            "Quantity",
            "Expiration Date",
            "Days Remaining",
            "Expiration Status",
            "Recommended Action"
        ])

        for product in sorted_inventory:
            writer.writerow([
                product["product_name"],
                product["category"],
                product["quantity"],
                product["expiration_date"],
                product["days_remaining"],
                product["status"],
                product["recommendation"]
            ])

        writer.writerow([])

        # CATEGORY EXPIRATION SUMMARY
        writer.writerow(["CATEGORY EXPIRATION SUMMARY"])
        writer.writerow([
            "Category",
            "Total Products",
            "Expired Products",
            "Expiration Rate"
        ])

        for category, records in category_records.items():

            total = records["total_products"]
            expired = records["expired_products"]

            rate = (expired / total) * 100 if total > 0 else 0

            writer.writerow([
                category,
                total,
                expired,
                f"{rate:.2f}%"
            ])

        writer.writerow([])

        # OVERALL INVENTORY SUMMARY
        writer.writerow(["OVERALL INVENTORY SUMMARY"])
        writer.writerow(["Metric", "Value"])

        for metric, value in overall_summary.items():
            writer.writerow([metric, value])

    print(f"\rReport successfully exported to {output_file}!")
