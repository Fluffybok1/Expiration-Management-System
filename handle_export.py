from exporting_report_csv import exporting_report_csv
from exporting_report_pdf import exporting_report_pdf


def handle_export(sorted_inventory, category_summary, overall_summary):

    print("\nDo you want to download this report?")
    print("1. Download as CSV")
    print("2. Download as PDF")
    print("3. No, go back")

    export_choice = input("\nEnter your choice: ").strip()

    if export_choice == "1":
        exporting_report_csv(sorted_inventory, category_summary, overall_summary)
    elif export_choice == "2":
        exporting_report_pdf(sorted_inventory, category_summary, overall_summary)
    elif export_choice == "3":
        print("Report download cancelled.")
    else:
        print("Invalid choice.")