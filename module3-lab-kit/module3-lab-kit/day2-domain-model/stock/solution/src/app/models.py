"""Domain model for the app's main record: Stock planner."""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"in_stock", "low", "out"}
ATTENTION_STATUS = "low"


@dataclass
class StockItem:
    sku: str
    product: str
    quantity: int
    last_counted: date
    status: str = "in_stock"


def parse_record(raw: dict) -> StockItem:
    """Turn one row of text values into one StockItem. Raise ValueError if anything is wrong."""
    try:
        record_id = raw["sku"].strip()
        product = raw["product"].strip()
        quantity = int(raw["quantity"])
        last_counted = date.fromisoformat(raw["last_counted"])
    except KeyError as err:
        raise ValueError(f"missing field {err} in {raw.get('sku', '?')}") from err
    except ValueError as err:
        raise ValueError(f"bad value in {raw.get('sku', '?')}: {err}") from err

    if quantity < 0:
        raise ValueError(f"quantity cannot be negative in {record_id}")

    status = raw.get("status", "in_stock").strip().lower()
    if status not in VALID_STATUSES:
        raise ValueError(f"unknown status '{status}' in {record_id}")

    return StockItem(record_id, product, quantity, last_counted, status)


def load_all(rows: list[dict]) -> tuple[list[StockItem], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    records: list[StockItem] = []
    errors: list[str] = []
    for row in rows:
        try:
            records.append(parse_record(row))
        except ValueError as err:
            errors.append(str(err))
    return records, errors


def count_by_status(records: list[StockItem]) -> dict[str, int]:
    """How many records are in each status, for every valid status."""
    return {s: sum(1 for r in records if r.status == s) for s in sorted(VALID_STATUSES)}


def needs_attention(records: list[StockItem]) -> list[str]:
    """IDs of the records in the attention status."""
    return [r.sku for r in records if r.status == ATTENTION_STATUS]


def total_value(records: list[StockItem]) -> int:
    """Sum of the quantity field over all records, rounded to 2 decimals."""
    return round(sum(r.quantity for r in records), 2)
