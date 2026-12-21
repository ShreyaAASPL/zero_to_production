"""Sample rows for the Invoice matching app, as text, the way they arrive from a file."""
APP = "Invoice matching"
CLASS_NAME = "Invoice"
FIELDS = ['invoice_id', 'vendor', 'amount', 'due_date', 'status']

ROWS = [
    {"invoice_id": "INV-001", "vendor": "Acme Supplies", "amount": "1200.50", "due_date": "2026-12-20", "status": "open"},
    {"invoice_id": "INV-002", "vendor": "Blue River Ltd", "amount": "560.00", "due_date": "2026-12-05", "status": "matched"},
    {"invoice_id": "INV-003", "vendor": "Acme Supplies", "amount": "89.99", "due_date": "2026-11-30", "status": "exception"},
    {"invoice_id": "INV-004", "vendor": "Nova Traders", "amount": "2500", "due_date": "2027-01-10", "status": "Open"},
    {"invoice_id": "INV-005", "vendor": "Blue River Ltd", "amount": "310.25", "due_date": "2026-12-01", "status": "exception"},
    {"invoice_id": "INV-006", "vendor": "Nova Traders", "amount": "abc", "due_date": "2026-12-15", "status": "open"},
    {"invoice_id": "INV-007", "vendor": "Acme Supplies", "amount": "75.00", "due_date": "2026-12-18", "status": "lost"},
    {"invoice_id": "INV-008", "vendor": "Zen Office", "amount": "430.00", "status": "open"},
]

# The right answers, used by check_models.py
EXPECTED = {'valid': 5, 'errors': 3, 'counts': {'exception': 2, 'matched': 1, 'open': 2}, 'attention': ['INV-003', 'INV-005'], 'total': 4660.74, 'bad_ids': ['INV-006', 'INV-007', 'INV-008']}
print(f"Sample data for {APP}: {len(ROWS)} rows, {EXPECTED['valid']} valid, {EXPECTED['errors']} errors")
