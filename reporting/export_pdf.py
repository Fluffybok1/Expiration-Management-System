
# Export inventory and expiration reports into PDF format.

from typing import Any
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def exporting_report_pdf(sorted_inventory, category_records, overall_summary, output_file):
    """Export the inventory report as a PDF file."""

    # Prepare the document styles for headings and table content.
    styles = getSampleStyleSheet()
    cell_style = ParagraphStyle(
        "TableCell",
        parent=styles["BodyText"],
        fontSize=9,
        leading=11,
    )

    # Prepare the sorted inventory table and identify expired product rows.
    inventory_data: list[list[Any]] = [[
        "Product Name",
        "Category",
        "Quantity",
        "Expiration Date",
        "Days Remaining",
        "Expiration Status",
        "Recommended Action",
    ]]
    expired_rows: list[int] = []

    # Add product details and record the positions of expired products.
    for row_idx, product in enumerate(sorted_inventory, start=1):
        inventory_data.append([
            Paragraph(str(product["product_name"]), cell_style),
            Paragraph(str(product["category"]), cell_style),
            product["quantity"],
            str(product["expiration_date"]),
            product["days_remaining"],
            Paragraph(str(product["status"]), cell_style),
            Paragraph(str(product["recommendation"]), cell_style),
        ])
        if str(product["status"]).strip().lower() == "expired":
            expired_rows.append(row_idx)

    # Prepare the category expiration summary and calculate each rate.
    category_data: list[list[Any]] = [
        ["Category", "Total Products", "Expired Products", "Expiration Rate"]
    ]
    for category, records in category_records.items():
        total = records["total_products"]
        expired = records["expired_products"]
        rate = (expired / total) * 100 if total > 0 else 0
        category_data.append([category, total, expired, f"{rate:.2f}%"])

    # Prepare the overall inventory summary as a table.
    summary_data: list[list[Any]] = [["Metric", "Value"]]
    for metric, value in overall_summary.items():
        summary_data.append([str(metric), str(value)])

    # Organize the three report sections and their table settings.
    sections = [
        ("SORTED INVENTORY REPORT", inventory_data, None, expired_rows),
        ("CATEGORY EXPIRATION SUMMARY", category_data, [70 * mm, 40 * mm, 40 * mm, 40 * mm], []),
        ("OVERALL INVENTORY SUMMARY", summary_data, [90 * mm, 50 * mm], []),
    ]

    # Create the document content and format each report table.
    content: list[Any] = []
    for i, (title, data, col_widths, highlight_rows) in enumerate(sections):
        table = Table(data, colWidths=col_widths, repeatRows=1)

        # Set the table headings, alignment, borders, and row appearance.
        style_commands = [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2F4F4F")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F2F2")]),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]

        # Highlight expired product rows in the inventory table.
        for row_idx in highlight_rows:
            style_commands.append(
                ("BACKGROUND", (0, row_idx), (-1, row_idx), colors.HexColor("#F8D7DA"))
            )

        # Apply the table formatting and add the section to the document.
        table.setStyle(TableStyle(style_commands))
        content += [Paragraph(title, styles["Heading2"]), Spacer(1, 6), table]

        # Add spacing between consecutive report sections.
        if i < len(sections) - 1:
            content.append(Spacer(1, 18))

    # Configure the PDF page size, orientation, and margins.
    doc = SimpleDocTemplate(
        output_file,
        pagesize=landscape(A4),
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm,
    )

    # Generate the final PDF report using the prepared content.
    doc.build(content)

    # Confirm that the PDF report was successfully created.
    print(f"\nReport successfully exported to {output_file}!")
