from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from file_naming import generate_filename

def exporting_report_pdf(sorted_inventory, category_records, overall_summary):
    """Export the inventory report as a PDF file."""

    output_file = generate_filename("pdf")
    
    styles = getSampleStyleSheet()
    cell_style = ParagraphStyle(
        "TableCell",
        parent=styles["BodyText"],
        fontSize=9,
        leading=11,
    )
    #Sorted Inventory
    inventory_data = [[
        "Product Name",
        "Category",
        "Quantity",
        "Expiration Date",
        "Days Remaining",
        "Expiration Status",
        "Recommended Action",
    ]]
    expired_rows = []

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

    #Category summary 
    category_data = [["Category", "Total Products", "Expired Products", "Expiration Rate"]]

    for category, records in category_records.items():
        total = records["total_products"]
        expired = records["expired_products"]
        rate = (expired / total) * 100 if total > 0 else 0
        category_data.append([category, total, expired, f"{rate:.2f}%"])

    #Overall summary 
    summary_data = [["Metric", "Value"]]

    for metric, value in overall_summary.items():
        summary_data.append([str(metric), str(value)])

    # Build all sections 
    sections = [
        ("SORTED INVENTORY REPORT", inventory_data, None, expired_rows),
        ("CATEGORY EXPIRATION SUMMARY", category_data,
         [70 * mm, 40 * mm, 40 * mm, 40 * mm], []),
        ("OVERALL INVENTORY SUMMARY", summary_data,
         [90 * mm, 50 * mm], []),
    ]

    content = []
    for i, (title, data, col_widths, highlight_rows) in enumerate(sections):
        table = Table(data, colWidths=col_widths, repeatRows=1)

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
        for row_idx in highlight_rows:
            style_commands.append(
                ("BACKGROUND", (0, row_idx), (-1, row_idx), colors.HexColor("#F8D7DA"))
            )
        table.setStyle(TableStyle(style_commands))

        content += [Paragraph(title, styles["Heading2"]), Spacer(1, 6), table]
        if i < len(sections) - 1:
            content.append(Spacer(1, 18))

    # Create the PDF 
    doc = SimpleDocTemplate(
        output_file,
        pagesize=landscape(A4),
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm,
    )
    doc.build(content)

    print(f"\rReport successfully exported to {output_file}!")