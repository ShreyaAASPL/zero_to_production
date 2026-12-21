"""Domain model for the app's main record: Invoice matching.

Fill in the four TODOs, in order. After each one, run:  python check_models.py
"""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"open", "matched", "exception"}
ATTENTION_STATUS = "exception"


@dataclass
class Invoice:
    invoice_id: str
    vendor: str
    amount: float
    due_date: date
    status: str = "open"


def parse_record(raw: dict) -> Invoice:
    """Turn one row of text values into one Invoice. Raise ValueError if anything is wrong."""
    try:
        record_id = raw["invoice_id"].strip()
        vendor = raw["vendor"].strip()
        amount = float(raw["amount"])
        due_date = date.fromisoformat(raw["due_date"])
    except KeyError as err:
        raise ValueError(f"missing field {err} in {raw.get('invoice_id', '?')}") from err
    except ValueError as err:
        raise ValueError(f"bad value in {raw.get('invoice_id', '?')}: {err}") from err

    if amount < 0:
        raise ValueError(f"amount cannot be negative in {record_id}")

    status = raw.get("status", "open").strip().lower()
    if status not in VALID_STATUSES:
        raise ValueError(f"unknown status '{status}' in {record_id}")

    return Invoice(record_id, vendor, amount, due_date, status)


def load_all(rows: list[dict]) -> tuple[list[Invoice], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    records: list[Invoice] = []
    errors: list[str] = []
    for row in rows:
        try:
            records.append(parse_record(row))
        except ValueError as err:
            errors.append(str(err))
    return records, errors


def count_by_status(records: list[Invoice]) -> dict[str, int]:
    """How many records are in each status, for every valid status."""
    return {s: sum(1 for r in records if r.status == s) for s in sorted(VALID_STATUSES)}


def needs_attention(records: list[Invoice]) -> list[str]:
    """IDs of the records in the attention status."""
    return [r.invoice_id for r in records if r.status == ATTENTION_STATUS]


def total_value(records: list[Invoice]) -> float:
    """Sum of the amount field over all records, rounded to 2 decimals."""
    return round(sum(r.amount for r in records), 2)
