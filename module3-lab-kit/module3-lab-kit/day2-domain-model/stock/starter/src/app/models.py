"""Domain model for the app's main record: Stock planner.

Fill in the four TODOs, in order. After each one, run:  python check_models.py
"""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"in_stock", "low", "out"}
ATTENTION_STATUS = "low"


# TODO 1: a dataclass named StockItem with five fields, in this order:
#   sku: str
#   product: str
#   quantity: int
#   last_counted: date
#   status: str, with the default value "in_stock"
@dataclass
class StockItem:
    sku: str
    product: str
    quantity: int
    last_counted: date
    status: str = "in_stock"

def parse_record(raw: dict) -> StockItem:
    """Turn one row of text values into one StockItem. Raise ValueError if anything is wrong.
    try: 
        sku = raw["sku"]
        product = raw["product"]
        quantity = int(raw["quantity"])
        last_counted = date.fromisoformat(raw["last_counted"])
        status = raw.get("status", "in_stock")
    except KeyError as err:
        raise ValueError(f"Missing field: {err.args[0]}")
    except ValueError as err:
        raise ValueError(f"Invalid value: {err}")
    
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    
    return StockItem(sku=sku, product=product, quantity=quantity, last_counted=last_counted, status=status)


def load_all(rows: list[dict]) -> tuple[list[StockItem], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    # TODO 3: a for loop over rows; try parse_record(row) and append to records;
    #         except ValueError as err: append str(err) to errors
    records: list[StockItem] = []
    errors: list[str] = []
    return records, errors


# TODO 4: write each body as ONE comprehension (or sum over a generator)
def count_by_status(records: list[StockItem]) -> dict[str, int]:
    """How many records are in each status, for every valid status (a dict comprehension)."""
    raise NotImplementedError("TODO 4a")


def needs_attention(records: list[StockItem]) -> list[str]:
    """IDs of the records whose status is ATTENTION_STATUS (a list comprehension)."""
    raise NotImplementedError("TODO 4b")


def total_value(records: list[StockItem]) -> int:
    """Sum of the quantity field over all records, rounded to 2 decimals."""
    raise NotImplementedError("TODO 4c")
