
import csv
import time

def exporting_report(sorted_inventory, category_records, overall_summary, OUTPUT_FILE):

    spinner = ["|", "/", "-", "\\"]

    for i in range(12):
        print(
            f"\r[{spinner[i % 4]}] Exporting report...",
            end="",
            flush=True
        )
        time.sleep(0.2)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:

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

    print(f"\rReport successfully exported to {OUTPUT_FILE}!")
