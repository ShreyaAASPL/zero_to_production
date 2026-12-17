"""Sample rows for the Stock planner app, as text, the way they arrive from a file."""
APP = "Stock planner"
CLASS_NAME = "StockItem"
FIELDS = ['sku', 'product', 'quantity', 'last_counted', 'status']

ROWS = [
    {"sku": "SKU-01", "product": "A4 paper", "quantity": "120", "last_counted": "2026-12-10", "status": "in_stock"},
    {"sku": "SKU-02", "product": "Blue pens", "quantity": "8", "last_counted": "2026-12-10", "status": "low"},
    {"sku": "SKU-03", "product": "Stapler", "quantity": "0", "last_counted": "2026-12-09", "status": "out"},
    {"sku": "SKU-04", "product": "Notebooks", "quantity": "15", "last_counted": "2026-12-11", "status": "Low"},
    {"sku": "SKU-05", "product": "Markers", "quantity": "40", "last_counted": "2026-12-11", "status": "in_stock"},
    {"sku": "SKU-06", "product": "Folders", "quantity": "many", "last_counted": "2026-12-12", "status": "in_stock"},
    {"sku": "SKU-07", "product": "Tape", "quantity": "5", "last_counted": "2026-12-12", "status": "reorder"},
    {"sku": "SKU-08", "product": "Clips", "quantity": "300", "status": "in_stock"},
]

# The right answers, used by check_models.py
EXPECTED = {'valid': 5, 'errors': 3, 'counts': {'in_stock': 2, 'low': 2, 'out': 1}, 'attention': ['SKU-02', 'SKU-04'], 'total': 183, 'bad_ids': ['SKU-06', 'SKU-07', 'SKU-08']}
