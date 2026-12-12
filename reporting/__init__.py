
# Manage report exporting and generate unique filenames.

import os
import re
from datetime import datetime

from .display import generate_report
from .export_csv import exporting_report_csv
from .export_pdf import exporting_report_pdf

EXPORT_DIR = "Export File"


# Create a filename based on the report format, category, and current date.
def generate_filename(extension, scope="all", prefix="inventory_report"):
    """Return a unique file path inside Export File/ with date, time, and scope."""

    # Create the export directory if it does not exist.
    os.makedirs(EXPORT_DIR, exist_ok=True)

    # Prepare the timestamp and a filename-safe category name.
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_scope = re.sub(r"[^a-z0-9]+", "_", scope.lower()).strip("_") or "all"
    filename = f"{prefix}_{safe_scope}_{timestamp}.{extension}"

    # Prevent existing reports from being overwritten.
    filepath = os.path.join(EXPORT_DIR, filename)
    counter = 1

    while os.path.exists(filepath):
        filepath = os.path.join(
            EXPORT_DIR, f"{prefix}_{safe_scope}_{timestamp}_{counter}.{extension}"
        )
        counter += 1

    return filepath


# Ask the user to choose a file format and export the selected report.
def handle_export(sorted_inventory, category_summary, overall_summary):
    """Prompt the user to export the report as CSV or PDF."""
    print("\nDo you want to download this report?")
    print("1. Download as CSV")
    print("2. Download as PDF")
    print("3. No, go back")

    export_choice = input("\nEnter your choice: ").strip()

    # Get the selected category for the exported filename.
    scope = overall_summary.get("Report Scope", "All Categories")

    # Export the report in the selected file format.
    if export_choice == "1":
        output_file = generate_filename("csv", scope=scope)
        exporting_report_csv(
            sorted_inventory, category_summary, overall_summary, output_file
        )
    elif export_choice == "2":
        output_file = generate_filename("pdf", scope=scope)
        exporting_report_pdf(
            sorted_inventory, category_summary, overall_summary, output_file
        )
    elif export_choice == "3":
        print("Report download cancelled.")
    else:
        print("Invalid choice.")


# Specify the functions available for import from this package.
__all__ = ["generate_report", "handle_export"]
