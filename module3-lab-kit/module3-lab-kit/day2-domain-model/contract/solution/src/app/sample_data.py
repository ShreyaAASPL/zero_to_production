"""Sample rows for the Contract tracker app, as text, the way they arrive from a file."""
APP = "Contract tracker"
CLASS_NAME = "Contract"
FIELDS = ['contract_id', 'party', 'value', 'renewal_date', 'status']

ROWS = [
    {"contract_id": "C-01", "party": "Acme Supplies", "value": "50000", "renewal_date": "2027-03-31", "status": "active"},
    {"contract_id": "C-02", "party": "Blue River Ltd", "value": "12000.50", "renewal_date": "2027-01-15", "status": "expiring"},
    {"contract_id": "C-03", "party": "Nova Traders", "value": "8000", "renewal_date": "2026-10-01", "status": "ended"},
    {"contract_id": "C-04", "party": "Zen Office", "value": "15000", "renewal_date": "2027-01-31", "status": "Expiring"},
    {"contract_id": "C-05", "party": "Acme Supplies", "value": "22000", "renewal_date": "2027-06-30", "status": "active"},
    {"contract_id": "C-06", "party": "Nova Traders", "value": "ten thousand", "renewal_date": "2027-02-01", "status": "active"},
    {"contract_id": "C-07", "party": "Blue River Ltd", "value": "9000", "renewal_date": "2027-04-01", "status": "paused"},
    {"contract_id": "C-08", "party": "Zen Office", "value": "3000", "status": "active"},
]

# The right answers, used by check_models.py
EXPECTED = {'valid': 5, 'errors': 3, 'counts': {'active': 2, 'ended': 1, 'expiring': 2}, 'attention': ['C-02', 'C-04'], 'total': 107000.5, 'bad_ids': ['C-06', 'C-07', 'C-08']}
