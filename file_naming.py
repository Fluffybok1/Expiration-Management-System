from datetime import datetime

def generate_filename(extension, prefix="inventory_report"):
    """Return a file name based on today's date, e.g. inventory_report_2026-12-11.pdf"""
    date_today = datetime.now().strftime("%Y-%m-%d")
    return f"{prefix}_{date_today}.{extension}"